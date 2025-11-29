#!/usr/bin/env python3
"""
Migrate existing compute research data to new dashboard format
"""

import sqlite3
import json
import sys
import os
from datetime import datetime
from dotenv import load_dotenv

# Add paths
sys.path.append('app-backend')
from app.models import Project, Experiment, ProjectPhase, compute_total
from app.database import engine, Session

load_dotenv()

def migrate_experiments():
    """Migrate experiments from old to new database format"""
    
    print("🔄 Migrating your existing compute research data...")
    
    # Connect to old database
    old_db = sqlite3.connect('dashboard.sqlite3')
    old_cursor = old_db.cursor()
    
    # Get existing experiments
    old_cursor.execute("""
        SELECT id, project, phase, payload, total, created_at 
        FROM experiments 
        ORDER BY created_at
    """)
    
    old_experiments = old_cursor.fetchall()
    print(f"📊 Found {len(old_experiments)} existing experiments")
    
    # Connect to new database
    with Session(engine) as session:
        # Get or create projects from old data
        project_names = list(set(exp[1] for exp in old_experiments))
        projects = {}
        
        for project_name in project_names:
            # Check if project exists
            existing_project = session.query(Project).filter(Project.name == project_name).first()
            if not existing_project:
                project = Project(
                    name=project_name,
                    description=f"Migrated from original compute research framework"
                )
                session.add(project)
                session.commit()
                session.refresh(project)
                projects[project_name] = project
            else:
                projects[project_name] = existing_project
        
        # Convert old experiments to new format
        for old_exp in old_experiments:
            old_id, project_name, phase, payload_str, total_score, created_at = old_exp
            
            # Parse payload if it exists
            try:
                payload = json.loads(payload_str) if payload_str else {}
            except:
                payload = {}
            
            # Extract or estimate scoring dimensions
            # Try to reverse-engineer from total score and payload
            estimated_scores = estimate_scores_from_total(total_score, payload)
            
            # Map old phase to new enum
            phase_mapping = {
                'Research': ProjectPhase.RESEARCH,
                'Validate': ProjectPhase.VALIDATE, 
                'Build': ProjectPhase.BUILD,
                'Deploy': ProjectPhase.DEPLOY,
                'Scale': ProjectPhase.SCALE,
                'research': ProjectPhase.RESEARCH,
                'validate': ProjectPhase.VALIDATE,
                'build': ProjectPhase.BUILD,
                'deploy': ProjectPhase.DEPLOY,
                'scale': ProjectPhase.SCALE
            }
            
            mapped_phase = phase_mapping.get(phase, ProjectPhase.RESEARCH)
            
            # Create new experiment
            new_experiment = Experiment(
                project_id=projects[project_name].id,
                project_name=project_name,
                phase=mapped_phase,
                notes=f"Migrated from original framework (ID: {old_id})",
                created_at=datetime.fromisoformat(created_at.replace('Z', '+00:00')) if created_at else datetime.now(),
                **estimated_scores,
                total_score=total_score or compute_total(estimated_scores)
            )
            
            session.add(new_experiment)
        
        session.commit()
        print("✅ Migration complete!")
        
        # Show summary
        experiments = session.query(Experiment).all()
        print(f"📈 Total experiments in new dashboard: {len(experiments)}")
        
        project_counts = {}
        for exp in experiments:
            project_counts[exp.project_name] = project_counts.get(exp.project_name, 0) + 1
        
        print("📊 Project breakdown:")
        for project, count in project_counts.items():
            print(f"   {project}: {count} experiments")
    
    old_db.close()

def estimate_scores_from_total(total_score, payload):
    """Estimate individual dimension scores from total score and payload"""
    
    if not total_score:
        total_score = 60.0  # Default
    
    # Try to extract hints from payload
    base_score = max(1, min(5, int(total_score / 20)))  # Scale 0-100 to 1-5
    
    # Create balanced scores that would produce similar total
    scores = {
        'rigor': base_score,
        'repro': base_score - 1 if base_score > 1 else base_score,
        'safety': base_score + 1 if base_score < 5 else base_score,
        'reliability': base_score,
        'efficiency': base_score,
        'delivery': base_score,
        'impact': base_score
    }
    
    # Adjust based on payload hints
    if payload:
        if 'safety' in str(payload).lower():
            scores['safety'] = min(5, scores['safety'] + 1)
        if 'performance' in str(payload).lower() or 'speed' in str(payload).lower():
            scores['efficiency'] = min(5, scores['efficiency'] + 1)
        if 'test' in str(payload).lower() or 'validation' in str(payload).lower():
            scores['reliability'] = min(5, scores['reliability'] + 1)
    
    return scores

if __name__ == "__main__":
    migrate_experiments()