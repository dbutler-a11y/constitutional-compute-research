#!/usr/bin/env python3
"""
Seed script for dashboard database.
Creates sample projects and experiments with varied scores.
"""

import os
import sys
import random
from datetime import datetime, timedelta
from dotenv import load_dotenv

# Add current directory to Python path
sys.path.append(os.path.dirname(__file__))

from app.models import Project, Experiment, ProjectPhase, compute_total
from app.database import engine, Session
from sqlmodel import select

load_dotenv()


def create_seed_data():
    """Create sample data for the dashboard"""
    
    # First ensure tables exist
    from app.database import create_db_and_tables
    create_db_and_tables()
    
    with Session(engine) as session:
        # Clear existing data using SQLModel exec
        session.exec(select(Experiment)).all()  # Just to test connection
        # For simplicity, let's skip clearing and just add data
        
        # Create projects
        projects_data = [
            {
                "name": "compute-brokerage-mvp",
                "description": "Constitutional compute marketplace MVP"
            },
            {
                "name": "ai-safety-framework", 
                "description": "Ethical AI boundary testing framework"
            }
        ]
        
        projects = []
        for proj_data in projects_data:
            project = Project(**proj_data)
            session.add(project)
            projects.append(project)
        
        session.commit()
        
        # Create experiments with varied scores
        experiment_templates = [
            {
                "project": "compute-brokerage-mvp",
                "phase": ProjectPhase.RESEARCH,
                "scores": {"rigor": 3, "repro": 2, "safety": 4, "reliability": 2, "efficiency": 2, "delivery": 3, "impact": 2},
                "notes": "Initial market research and feasibility study"
            },
            {
                "project": "compute-brokerage-mvp", 
                "phase": ProjectPhase.VALIDATE,
                "scores": {"rigor": 4, "repro": 3, "safety": 4, "reliability": 3, "efficiency": 3, "delivery": 4, "impact": 3},
                "notes": "Customer validation and MVP prototype"
            },
            {
                "project": "compute-brokerage-mvp",
                "phase": ProjectPhase.BUILD,
                "scores": {"rigor": 4, "repro": 4, "safety": 5, "reliability": 4, "efficiency": 4, "delivery": 5, "impact": 4},
                "notes": "Full implementation with constitutional governance"
            },
            {
                "project": "compute-brokerage-mvp",
                "phase": ProjectPhase.DEPLOY,
                "scores": {"rigor": 5, "repro": 4, "safety": 5, "reliability": 5, "efficiency": 4, "delivery": 5, "impact": 5},
                "notes": "Production deployment and monitoring"
            },
            {
                "project": "ai-safety-framework",
                "phase": ProjectPhase.RESEARCH,
                "scores": {"rigor": 2, "repro": 1, "safety": 3, "reliability": 2, "efficiency": 2, "delivery": 2, "impact": 2},
                "notes": "Literature review and safety requirements analysis"
            },
            {
                "project": "ai-safety-framework",
                "phase": ProjectPhase.VALIDATE,
                "scores": {"rigor": 3, "repro": 2, "safety": 4, "reliability": 3, "efficiency": 2, "delivery": 3, "impact": 3},
                "notes": "Pilot testing with boundary scenarios"
            },
            {
                "project": "ai-safety-framework",
                "phase": ProjectPhase.BUILD,
                "scores": {"rigor": 4, "repro": 4, "safety": 5, "reliability": 4, "efficiency": 3, "delivery": 4, "impact": 4},
                "notes": "Constitutional guardian and execution framework"
            },
            {
                "project": "ai-safety-framework",
                "phase": ProjectPhase.DEPLOY,
                "scores": {"rigor": 5, "repro": 5, "safety": 5, "reliability": 5, "efficiency": 4, "delivery": 5, "impact": 5},
                "notes": "Production ethical boundary testing system"
            },
            {
                "project": "compute-brokerage-mvp",
                "phase": ProjectPhase.SCALE,
                "scores": {"rigor": 4, "repro": 4, "safety": 4, "reliability": 4, "efficiency": 5, "delivery": 4, "impact": 5},
                "notes": "Cost optimization and multi-provider orchestration"
            },
            {
                "project": "ai-safety-framework",
                "phase": ProjectPhase.SCALE,
                "scores": {"rigor": 5, "repro": 5, "safety": 5, "reliability": 5, "efficiency": 4, "delivery": 4, "impact": 5},
                "notes": "Research publication and framework dissemination"
            }
        ]
        
        # Create experiments with timestamps spread over the last 30 days
        base_date = datetime.utcnow() - timedelta(days=30)
        
        for i, exp_template in enumerate(experiment_templates):
            # Find the project
            project = next(p for p in projects if p.name == exp_template["project"])
            
            # Calculate total score
            total_score = compute_total(exp_template["scores"])
            
            # Create experiment with staggered timestamps
            created_at = base_date + timedelta(days=i * 3, hours=random.randint(0, 23))
            
            experiment = Experiment(
                project_id=project.id,
                project_name=project.name,
                phase=exp_template["phase"],
                notes=exp_template["notes"],
                rigor=exp_template["scores"]["rigor"],
                repro=exp_template["scores"]["repro"],
                safety=exp_template["scores"]["safety"],
                reliability=exp_template["scores"]["reliability"],
                efficiency=exp_template["scores"]["efficiency"],
                delivery=exp_template["scores"]["delivery"],
                impact=exp_template["scores"]["impact"],
                total_score=total_score,
                created_at=created_at
            )
            
            session.add(experiment)
        
        session.commit()
        
        print(f"✅ Seeded database with {len(projects)} projects and {len(experiment_templates)} experiments")
        
        # Print summary
        experiments = session.query(Experiment).all()
        avg_score = sum(exp.total_score for exp in experiments) / len(experiments)
        print(f"📊 Average score: {avg_score:.1f}%")
        
        phase_counts = {}
        for exp in experiments:
            phase = exp.phase.value
            phase_counts[phase] = phase_counts.get(phase, 0) + 1
        
        print("📈 Phase distribution:")
        for phase, count in phase_counts.items():
            print(f"   {phase}: {count}")


if __name__ == "__main__":
    print("🌱 Seeding dashboard database...")
    create_seed_data()
    print("✨ Seed complete!")