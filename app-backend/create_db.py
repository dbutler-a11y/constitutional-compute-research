#!/usr/bin/env python3
"""
Create database tables for the dashboard.
"""

import sys
import os
from dotenv import load_dotenv

# Add current directory to Python path
sys.path.append(os.path.dirname(__file__))

from app.database import create_db_and_tables

load_dotenv()

if __name__ == "__main__":
    print("🗃️ Creating database tables...")
    create_db_and_tables()
    print("✅ Database tables created!")