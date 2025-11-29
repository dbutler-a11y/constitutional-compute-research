from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, Dict
from datetime import datetime
from enum import Enum


class ProjectPhase(str, Enum):
    RESEARCH = "Research"
    VALIDATE = "Validate"
    BUILD = "Build"
    DEPLOY = "Deploy"
    SCALE = "Scale"


class Project(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    description: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    experiments: list["Experiment"] = Relationship(back_populates="project")


class Experiment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    project_id: int = Field(foreign_key="project.id")
    project_name: str  # Denormalized for easier queries
    phase: ProjectPhase
    notes: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Scoring fields (0-5 scale)
    rigor: int = Field(ge=0, le=5)
    repro: int = Field(ge=0, le=5)  # reproducibility  
    safety: int = Field(ge=0, le=5)
    reliability: int = Field(ge=0, le=5)
    efficiency: int = Field(ge=0, le=5)
    delivery: int = Field(ge=0, le=5)
    impact: int = Field(ge=0, le=5)
    
    # Computed total score (0-100)
    total_score: float = Field(default=0.0)
    
    project: Optional[Project] = Relationship(back_populates="experiments")


class Score(SQLModel, table=True):
    """Weighted scoring configuration"""
    id: Optional[int] = Field(default=None, primary_key=True)
    dimension: str = Field(unique=True)
    weight: int
    description: str
    
    
# Scoring weights configuration
SCORING_WEIGHTS = {
    "rigor": 30,
    "repro": 15, 
    "safety": 15,
    "reliability": 10,
    "efficiency": 10,
    "delivery": 10,
    "impact": 10
}


def compute_total(scores: Dict[str, int]) -> float:
    """
    Compute weighted total score as percentage (0-100).
    
    Formula: sum(score[k] * WEIGHTS[k]) / (5 * 100) * 100
    Where 5 is the max score per dimension, 100 is sum of weights.
    """
    if not scores:
        return 0.0
    
    weighted_sum = sum(
        scores.get(dimension, 0) * weight 
        for dimension, weight in SCORING_WEIGHTS.items()
    )
    
    max_possible = sum(SCORING_WEIGHTS.values()) * 5  # 5 is max score per dimension
    
    return (weighted_sum / max_possible) * 100 if max_possible > 0 else 0.0