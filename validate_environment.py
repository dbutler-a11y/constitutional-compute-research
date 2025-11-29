#!/usr/bin/env python3
"""validate_environment.py - Verify reproducibility environment."""

import sys
import platform
import subprocess
import importlib.util
from pathlib import Path

def check_python_version():
    """Ensure Python 3.8+."""
    version = sys.version_info
    if version < (3, 8):
        raise RuntimeError(f"Python 3.8+ required, got {version}")
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")

def check_dependencies():
    """Verify required packages installed."""
    required = ["fastapi", "uvicorn", "pydantic", "requests"]
    for pkg in required:
        if importlib.util.find_spec(pkg) is None:
            raise ImportError(f"Required package {pkg} not found")
    print("✓ Dependencies satisfied")

def check_file_structure():
    """Verify expected file structure."""
    required_files = [
        "app.py", 
        "eval/run.py",
        "templates/index.html",
        "docs/constitution.md",
        "Makefile"
    ]
    for filepath in required_files:
        if not Path(filepath).exists():
            raise FileNotFoundError(f"Required file missing: {filepath}")
    print("✓ File structure valid")

def check_permissions():
    """Check execute permissions on key files."""
    executable_files = ["eval/run.py"]
    for filepath in executable_files:
        path = Path(filepath)
        if path.exists() and not path.stat().st_mode & 0o111:
            print(f"Warning: {filepath} not executable, fixing...")
            path.chmod(path.stat().st_mode | 0o755)

def main():
    print("=== Environment Validation ===")
    try:
        check_python_version()
        check_dependencies() 
        check_file_structure()
        check_permissions()
        print("✓ Environment validation passed")
        return 0
    except Exception as e:
        print(f"✗ Environment validation failed: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())