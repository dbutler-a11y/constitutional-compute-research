#!/usr/bin/env python3
"""
Clean up malicious test entries from migrated data
"""

import sys
import os
from dotenv import load_dotenv

# Add current directory to Python path
sys.path.append(os.path.dirname(__file__))

from app.models import Project, Experiment
from app.database import engine, Session
from sqlmodel import select

load_dotenv()

def cleanup_malicious_entries():
    """Remove SQL injection test entries"""
    
    print("🧹 Cleaning up malicious test entries...")
    
    with Session(engine) as session:
        # Identify malicious project patterns
        malicious_patterns = [
            "'; DROP TABLE",
            "' OR '1'='1'",
            "' UNION SELECT",
            "'; INSERT INTO"
        ]
        
        # Find and delete malicious projects and their experiments
        deleted_projects = 0
        deleted_experiments = 0
        
        for pattern in malicious_patterns:
            # Find projects with malicious names
            malicious_projects = session.exec(
                select(Project).where(Project.name.contains(pattern))
            ).all()
            
            for project in malicious_projects:
                print(f"🗑️  Deleting malicious project: {project.name}")
                
                # Delete associated experiments
                experiments = session.exec(
                    select(Experiment).where(Experiment.project_id == project.id)
                ).all()
                
                for exp in experiments:
                    session.delete(exp)
                    deleted_experiments += 1
                
                # Delete the project
                session.delete(project)
                deleted_projects += 1
        
        session.commit()
        
        print(f"✅ Cleanup complete!")
        print(f"🗑️  Deleted {deleted_projects} malicious projects")
        print(f"🗑️  Deleted {deleted_experiments} malicious experiments")
        
        # Show clean summary
        remaining_experiments = session.exec(select(Experiment)).all()
        print(f"📈 Remaining experiments: {len(remaining_experiments)}")
        
        project_counts = {}
        for exp in remaining_experiments:
            project_counts[exp.project_name] = project_counts.get(exp.project_name, 0) + 1
        
        print("📊 Clean project breakdown:")
        for project, count in project_counts.items():
            print(f"   {project}: {count} experiments")

if __name__ == "__main__":
    cleanup_malicious_entries()