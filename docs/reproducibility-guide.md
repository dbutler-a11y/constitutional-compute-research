# Reproducibility Guide

## Overview

This guide ensures that all computational experiments in the Constitutional Compute Research Framework can be independently verified and replicated. Following these procedures is mandatory for publication-quality research.

## Quick Start

```bash
# Complete reproduction in one command
make reproduce

# Or step by step:
make setup           # Install dependencies
make validate        # Check environment 
make eval           # Run full evaluation
make paper-metrics  # Generate paper statistics
```

## Reproducibility Checklist

### Environment Setup
- [ ] Python version documented (min 3.8+)
- [ ] All dependencies pinned in `requirements.txt` 
- [ ] Environment hash captured in `artifacts/environment.txt`
- [ ] Git commit SHA recorded (if applicable)
- [ ] System platform and architecture noted

### Experimental Configuration  
- [ ] Random seeds set for all stochastic processes
- [ ] Configuration files version controlled
- [ ] Input data sources documented with licenses
- [ ] Non-deterministic operations explicitly noted
- [ ] Hyperparameters logged with justification

### Data Management
- [ ] Input data integrity verified (checksums)
- [ ] Data preprocessing steps automated and versioned
- [ ] Synthetic data generation procedures documented
- [ ] Privacy/anonymization steps documented
- [ ] Data split procedures deterministic

### Computational Execution
- [ ] Containerization preferred (Docker/Singularity)
- [ ] Resource requirements specified (CPU/GPU/memory)
- [ ] Execution time estimates provided
- [ ] Parallel processing configurations documented
- [ ] Error handling and retry logic specified

### Output Validation
- [ ] Output formats standardized (JSONL for experiments)
- [ ] Statistical significance testing applied
- [ ] Confidence intervals calculated and reported
- [ ] Failure cases analyzed and documented
- [ ] Comparison with established baselines

## Environment Management

### Creating Reproducible Environment

```bash
# Capture current environment
python3 -m pip freeze > requirements-frozen.txt

# Export environment details
python3 -c "
import sys, platform, os, hashlib
print(f'Python: {sys.version}')
print(f'Platform: {platform.platform()}') 
print(f'Architecture: {platform.architecture()}')
print(f'Working Directory: {os.getcwd()}')
print(f'Environment Hash: {hashlib.md5(str(sys.version + platform.platform()).encode()).hexdigest()[:8]}')
" > environment.txt
```

### Restoring Environment

```bash
# Install exact versions
python3 -m pip install -r requirements-frozen.txt

# Verify environment matches
python3 verify_environment.py
```

## Seed Management

### Setting Seeds

```python
import random
import numpy as np
import os

def set_global_seed(seed: int = 1337):
    """Set seeds for reproducible results across all libraries."""
    random.seed(seed)
    np.random.seed(seed)
    os.environ['PYTHONHASHSEED'] = str(seed)
    
    # For GPU workloads (if applicable)
    try:
        import torch
        torch.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)
        torch.backends.cudnn.deterministic = True
        torch.backends.cudnn.benchmark = False
    except ImportError:
        pass
        
    # For TensorFlow (if applicable)
    try:
        import tensorflow as tf
        tf.random.set_seed(seed)
    except ImportError:
        pass

# Usage in experiments
set_global_seed(args.seed)
```

### Seed Documentation

```python
# Log seed usage in experiment results
result = {
    "global_seed": args.seed,
    "instance_seed": args.seed + replica_id,  # Unique per replica
    "numpy_state": np.random.get_state(),     # Capture RNG state
    "timestamp": datetime.utcnow().isoformat()
}
```

## Configuration Management

### YAML Configuration Template

```yaml
# config.yaml
experiment:
  name: "constitutional-compute-eval"
  version: "1.0"
  seed: 1337
  
data:
  providers: ["aws", "spot", "market"]
  workloads: ["train_small", "infer_llm"]
  replicas: 5
  
execution:
  parallel: true
  timeout_seconds: 300
  retry_attempts: 3
  
output:
  format: "jsonl"
  location: "artifacts/"
  compression: false

reproducibility:
  capture_environment: true
  save_intermediate: false  
  validate_outputs: true
```

### Loading Configuration

```python
import yaml
from dataclasses import dataclass
from typing import List

@dataclass  
class ExperimentConfig:
    name: str
    seed: int
    providers: List[str]
    workloads: List[str]
    replicas: int
    
    @classmethod
    def from_yaml(cls, path: str):
        with open(path, 'r') as f:
            config = yaml.safe_load(f)
        return cls(
            name=config['experiment']['name'],
            seed=config['experiment']['seed'], 
            providers=config['data']['providers'],
            workloads=config['data']['workloads'],
            replicas=config['data']['replicas']
        )

# Usage
config = ExperimentConfig.from_yaml('config.yaml')
set_global_seed(config.seed)
```

## Data Integrity

### Checksum Verification

```python
import hashlib
from pathlib import Path

def compute_file_hash(filepath: Path) -> str:
    """Compute SHA256 hash of file for integrity verification."""
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256_hash.update(chunk)
    return sha256_hash.hexdigest()

def verify_data_integrity(data_manifest: dict):
    """Verify all input files match expected hashes."""
    for filepath, expected_hash in data_manifest.items():
        actual_hash = compute_file_hash(Path(filepath))
        if actual_hash != expected_hash:
            raise ValueError(f"Hash mismatch for {filepath}: expected {expected_hash}, got {actual_hash}")
    print("✓ All data integrity checks passed")

# Example manifest
DATA_MANIFEST = {
    "artifacts/smoke-test.jsonl": "abc123...",
    "configs/eval.yaml": "def456..."
}
```

### Synthetic Data Generation

```python
def generate_synthetic_workload_data(seed: int = 1337):
    """Generate reproducible synthetic workload configurations."""
    random.seed(seed)
    
    workloads = []
    for workload_type in ["train_small", "infer_llm", "batch_processing"]:
        for i in range(10):  # 10 variants per type
            workloads.append({
                "id": f"{workload_type}_{i:02d}",
                "type": workload_type,
                "duration_hours": random.uniform(0.1, 24.0),
                "gpu_memory_gb": random.randint(8, 80),
                "cpu_cores": random.randint(2, 32),
                "seed": seed + i  # Unique seed per workload
            })
    
    return workloads
```

## Output Standardization

### JSONL Format Standard

```python
from dataclasses import dataclass, asdict
import json
from datetime import datetime
from typing import Optional

@dataclass
class ExperimentResult:
    """Standardized result format for all experiments."""
    # Experiment metadata
    experiment_id: str
    run_id: str 
    timestamp: str
    seed: int
    config_hash: str
    
    # Provider/workload info
    provider: str
    workload: str
    region: str
    
    # Performance metrics  
    cost_per_hour: float
    latency_seconds: float
    success_rate: float
    
    # Additional context
    notes: Optional[str] = None
    tags: Optional[list] = None
    
    def to_jsonl_line(self) -> str:
        """Convert to JSONL format."""
        return json.dumps(asdict(self))

# Usage
result = ExperimentResult(
    experiment_id="const-compute-001",
    run_id="run_20250906_001",
    timestamp=datetime.utcnow().isoformat(),
    seed=1337,
    config_hash="abc123",
    provider="aws",
    workload="infer_llm", 
    region="us-east-1",
    cost_per_hour=31.20,
    latency_seconds=45.0,
    success_rate=0.95
)

with open("results.jsonl", "a") as f:
    f.write(result.to_jsonl_line() + "\n")
```

## Validation Scripts

### Environment Validation

```python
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
    required = ["fastapi", "uvicorn", "pydantic", "requests", "numpy"]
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

def main():
    print("=== Environment Validation ===")
    check_python_version()
    check_dependencies() 
    check_file_structure()
    print("✓ Environment validation passed")

if __name__ == "__main__":
    main()
```

### Result Validation

```python
#!/usr/bin/env python3
"""validate_results.py - Verify experiment result integrity."""

import json
import statistics
from pathlib import Path
from typing import List, Dict

def load_jsonl(filepath: Path) -> List[Dict]:
    """Load JSONL file with error handling."""
    results = []
    with open(filepath, 'r') as f:
        for line_num, line in enumerate(f, 1):
            try:
                results.append(json.loads(line.strip()))
            except json.JSONDecodeError as e:
                print(f"Warning: Invalid JSON on line {line_num}: {e}")
    return results

def validate_results(results: List[Dict]):
    """Validate experiment results for consistency."""
    if not results:
        raise ValueError("No results found")
    
    # Check required fields
    required_fields = ["provider", "workload", "success", "seed"]
    for i, result in enumerate(results):
        for field in required_fields:
            if field not in result:
                raise ValueError(f"Missing required field '{field}' in result {i}")
    
    # Statistical validation
    success_rate = sum(1 for r in results if r["success"]) / len(results)
    if success_rate < 0.5:
        print(f"Warning: Low success rate {success_rate:.1%}")
    
    # Seed consistency  
    seeds = [r["seed"] for r in results]
    if len(set(seeds)) < len(seeds) // 10:  # Expect some seed diversity
        print("Warning: Limited seed diversity detected")
    
    print(f"✓ Validated {len(results)} results")
    print(f"  Success rate: {success_rate:.1%}")
    print(f"  Unique seeds: {len(set(seeds))}")

def main():
    result_files = list(Path("artifacts").glob("*.jsonl"))
    if not result_files:
        print("No JSONL result files found in artifacts/")
        return
    
    for filepath in result_files:
        print(f"=== Validating {filepath} ===")
        results = load_jsonl(filepath)
        validate_results(results)

if __name__ == "__main__":
    main()
```

## Container Setup (Optional)

### Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    make \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Set environment variables for reproducibility
ENV PYTHONHASHSEED=1337
ENV PYTHONPATH=/app

# Default command
CMD ["make", "reproduce"]
```

### Docker Compose

```yaml
version: '3.8'

services:
  compute-research:
    build: .
    volumes:
      - ./artifacts:/app/artifacts
      - ./results:/app/results
    environment:
      - PYTHONHASHSEED=1337
      - DASH_DB=/app/artifacts/dashboard.sqlite3
    ports:
      - "8000:8000"
    command: make dashboard
```

## Common Issues & Solutions

### Dependency Conflicts

```bash
# Create isolated environment
python3 -m venv venv-repro
source venv-repro/bin/activate
pip install -r requirements-frozen.txt
```

### Non-deterministic Operations

```python
# Document non-deterministic operations
def log_nondeterministic_op(operation: str, context: dict):
    """Log operations that cannot be made deterministic."""
    print(f"NON-DETERMINISTIC: {operation}")
    print(f"Context: {context}")
    
# Example usage
log_nondeterministic_op(
    "network_latency_measurement", 
    {"provider": "aws", "region": "us-east-1", "note": "depends on real-time network conditions"}
)
```

### Platform Differences

```python
import platform

def get_platform_info():
    """Capture platform-specific information."""
    return {
        "system": platform.system(),
        "machine": platform.machine(), 
        "processor": platform.processor(),
        "python_implementation": platform.python_implementation(),
        "python_version": platform.python_version()
    }

# Log platform info in results
result["platform_info"] = get_platform_info()
```

## Compliance Verification

### Pre-Publication Checklist

- [ ] All experiments run with fixed seeds
- [ ] Environment fully documented and capturable  
- [ ] One-command reproduction verified on clean system
- [ ] Statistical tests include confidence intervals
- [ ] Baseline comparisons use identical experimental setup
- [ ] Failure cases analyzed and documented
- [ ] Code released under permissive license
- [ ] Data usage complies with licensing terms

### Reproducibility Score

Calculate reproducibility score based on:
- Environment capture completeness (25%)
- Seed/configuration management (25%) 
- Output standardization (20%)
- Documentation quality (15%)
- Independent verification (15%)

Target: >90% reproducibility score for publication.

## Support & Resources

- **Issues**: Report reproducibility problems in GitHub Issues
- **Documentation**: Additional guides in `docs/` directory  
- **Community**: Join discussions on reproducibility best practices
- **Citation**: Include reproducibility score in paper citations

---

*This guide is version controlled. Check `docs/reproducibility-guide.md` for the latest version.*