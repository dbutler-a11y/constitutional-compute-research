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

# Add current directory to Python path
sys.path.append(os.path.dirname(__file__))

from app.models import Project, Experiment, ProjectPhase, compute_total
from app.database import engine, Session

load_dotenv()

def migrate_experiments():
    """Migrate experiments from old to new database format"""
    
    print("🔄 Migrating your existing compute research data...")
    
    # Connect to old database
    old_db_path = '../dashboard.sqlite3'
    if not os.path.exists(old_db_path):
        print("❌ Original database not found at ../dashboard.sqlite3")
        return
    
    old_db = sqlite3.connect(old_db_path)
    old_cursor = old_db.cursor()
    
    # Get existing experiments
    old_cursor.execute("""
        SELECT id, project, phase, payload, total, created_at 
        FROM experiments 
        ORDER BY created_at
    """)
    
    old_experiments = old_cursor.fetchall()
    print(f"📊 Found {len(old_experiments)} existing experiments")
    
    if not old_experiments:
        print("ℹ️  No experiments to migrate")
        old_db.close()
        return
    
    # Show what we found
    for exp in old_experiments:
        print(f"   • {exp[1]} - {exp[2]} - Score: {exp[4]}")
    
    # Connect to new database
    with Session(engine) as session:
        # Get or create projects from old data
        project_names = list(set(exp[1] for exp in old_experiments if exp[1]))
        projects = {}
        
        for project_name in project_names:
            # Check if project exists using session.exec()
            from sqlmodel import select
            existing_project = session.exec(select(Project).where(Project.name == project_name)).first()
            if not existing_project:
                project = Project(
                    name=project_name,
                    description=f"Migrated from original compute research framework"
                )
                session.add(project)
                session.commit()
                session.refresh(project)
                projects[project_name] = project
                print(f"✨ Created project: {project_name}")
            else:
                projects[project_name] = existing_project
                print(f"📁 Found existing project: {project_name}")
        
        # Convert old experiments to new format
        migrated_count = 0
        for old_exp in old_experiments:
            old_id, project_name, phase, payload_str, total_score, created_at = old_exp
            
            if not project_name:
                continue
                
            # Parse payload if it exists
            try:
                payload = json.loads(payload_str) if payload_str else {}
            except:
                payload = {}
            
            # Extract or estimate scoring dimensions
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
            
            # Parse created_at
            try:
                if created_at:
                    created_dt = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                else:
                    created_dt = datetime.now()
            except:
                created_dt = datetime.now()
            
            # Create new experiment
            new_experiment = Experiment(
                project_id=projects[project_name].id,
                project_name=project_name,
                phase=mapped_phase,
                notes=f"Migrated from original framework (Legacy ID: {old_id})",
                created_at=created_dt,
                rigor=estimated_scores['rigor'],
                repro=estimated_scores['repro'],
                safety=estimated_scores['safety'],
                reliability=estimated_scores['reliability'],
                efficiency=estimated_scores['efficiency'],
                delivery=estimated_scores['delivery'],
                impact=estimated_scores['impact'],
                total_score=total_score if total_score else compute_total(estimated_scores)
            )
            
            session.add(new_experiment)
            migrated_count += 1
        
        session.commit()
        print(f"✅ Migration complete! Migrated {migrated_count} experiments")
        
        # Show summary
        from sqlmodel import select
        experiments = session.exec(select(Experiment)).all()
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
        'repro': max(1, base_score - 1),
        'safety': min(5, base_score + 1),
        'reliability': base_score,
        'efficiency': base_score,
        'delivery': base_score,
        'impact': base_score
    }
    
    # Adjust based on payload hints
    if payload:
        payload_str = str(payload).lower()
        if 'safety' in payload_str:
            scores['safety'] = min(5, scores['safety'] + 1)
        if 'performance' in payload_str or 'speed' in payload_str:
            scores['efficiency'] = min(5, scores['efficiency'] + 1)
        if 'test' in payload_str or 'validation' in payload_str:
            scores['reliability'] = min(5, scores['reliability'] + 1)
        if 'research' in payload_str:
            scores['rigor'] = min(5, scores['rigor'] + 1)
    
    return scores

if __name__ == "__main__":
    migrate_experiments()