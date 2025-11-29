from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from sqlmodel import Session, select
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import os
import json
import asyncio
from datetime import datetime
from dotenv import load_dotenv

from .models import Project, Experiment, ProjectPhase, compute_total
from .database import create_db_and_tables, get_session

load_dotenv()

app = FastAPI(title="Dashboard API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Key from environment
DASH_API_KEY = os.getenv("DASH_API_KEY", "dev-secret")

# Key monitoring
MONITORED_KEYS = [
    "ANTHROPIC_API_KEY",
    "OPENAI_API_KEY", 
    "GOOGLE_API_KEY",
    "AWS_ACCESS_KEY_ID"
]


def verify_api_key(x_api_key: str = Header(None)) -> bool:
    """Verify API key for protected endpoints"""
    if x_api_key != DASH_API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return True


def print_key_status():
    """Print API key status on startup"""
    print("\n🔑 Key Status:")
    for key in MONITORED_KEYS:
        value = os.getenv(key)
        status = "✅" if value else "❌"
        print(f"   {key}: {status}")
    print()


@app.on_event("startup")
def startup_event():
    create_db_and_tables()
    print_key_status()


# Request/Response models
class ExperimentRequest(BaseModel):
    project: str
    phase: ProjectPhase
    scores: Dict[str, int]  # rigor, repro, safety, reliability, efficiency, delivery, impact
    notes: Optional[str] = None


class ExperimentResponse(BaseModel):
    id: int
    project_name: str
    phase: str
    total_score: float
    created_at: datetime
    notes: Optional[str]
    scores: Dict[str, int]


class SummaryResponse(BaseModel):
    series: List[Dict[str, Any]]  # [{t: timestamp, total: score}]
    counts: Dict[str, int]  # {phase: count}
    

# API Endpoints
@app.post("/api/experiment")
def create_experiment(
    request: ExperimentRequest,
    session: Session = Depends(get_session),
    authenticated: bool = Depends(verify_api_key)
):
    """Create new experiment with scoring"""
    
    # Validate scores
    for dimension, score in request.scores.items():
        if not (0 <= score <= 5):
            raise HTTPException(
                status_code=422, 
                detail=f"Score for {dimension} must be between 0 and 5, got {score}"
            )
    
    # Get or create project
    project_stmt = select(Project).where(Project.name == request.project)
    project = session.exec(project_stmt).first()
    
    if not project:
        project = Project(name=request.project)
        session.add(project)
        session.commit()
        session.refresh(project)
    
    # Calculate total score
    total_score = compute_total(request.scores)
    
    # Create experiment
    experiment = Experiment(
        project_id=project.id,
        project_name=request.project,
        phase=request.phase,
        notes=request.notes,
        rigor=request.scores.get("rigor", 0),
        repro=request.scores.get("repro", 0),
        safety=request.scores.get("safety", 0),
        reliability=request.scores.get("reliability", 0),
        efficiency=request.scores.get("efficiency", 0),
        delivery=request.scores.get("delivery", 0),
        impact=request.scores.get("impact", 0),
        total_score=total_score
    )
    
    session.add(experiment)
    session.commit()
    session.refresh(experiment)
    
    return {
        "id": experiment.id,
        "project": experiment.project_name,
        "phase": experiment.phase,
        "total_score": experiment.total_score,
        "timestamp": experiment.created_at
    }


@app.get("/api/experiments")
def get_experiments(
    limit: int = 100,
    session: Session = Depends(get_session)
) -> List[ExperimentResponse]:
    """Get experiments with optional limit"""
    
    stmt = select(Experiment).order_by(Experiment.created_at.desc()).limit(limit)
    experiments = session.exec(stmt).all()
    
    return [
        ExperimentResponse(
            id=exp.id,
            project_name=exp.project_name,
            phase=exp.phase.value,
            total_score=exp.total_score,
            created_at=exp.created_at,
            notes=exp.notes,
            scores={
                "rigor": exp.rigor,
                "repro": exp.repro,
                "safety": exp.safety,
                "reliability": exp.reliability,
                "efficiency": exp.efficiency,
                "delivery": exp.delivery,
                "impact": exp.impact
            }
        )
        for exp in experiments
    ]


@app.get("/api/summary") 
def get_summary(session: Session = Depends(get_session)) -> SummaryResponse:
    """Get summary data for dashboard"""
    
    experiments = session.exec(select(Experiment)).all()
    
    # Time series data
    series = [
        {
            "t": exp.created_at.isoformat(),
            "total": exp.total_score
        }
        for exp in sorted(experiments, key=lambda x: x.created_at)
    ]
    
    # Phase counts
    counts = {}
    for exp in experiments:
        phase = exp.phase.value
        counts[phase] = counts.get(phase, 0) + 1
    
    return SummaryResponse(series=series, counts=counts)


@app.get("/api/keycheck")
def check_keys():
    """Check API key status"""
    status = {}
    for key in MONITORED_KEYS:
        status[key] = {
            "present": bool(os.getenv(key)),
            "name": key
        }
    return status


# Optional: SSE endpoint for live updates
@app.get("/api/stream/summary")
async def stream_summary(session: Session = Depends(get_session)):
    """Server-sent events for live summary updates"""
    
    async def event_stream():
        while True:
            summary = get_summary(session)
            data = json.dumps(summary.dict())
            yield f"data: {data}\n\n"
            await asyncio.sleep(5)  # Update every 5 seconds
    
    return StreamingResponse(
        event_stream(),
        media_type="text/plain",
        headers={"Cache-Control": "no-cache"}
    )


# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow()}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)