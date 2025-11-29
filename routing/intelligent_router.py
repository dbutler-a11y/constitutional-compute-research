#!/usr/bin/env python3
"""
Intelligent Workload Routing System
Integrates cost optimization with provider evaluation for automatic routing decisions
"""

import sys
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
import logging

sys.path.append(str(Path(__file__).parent.parent))
from optimization.cost_optimizer import (
    ConstitutionalCostOptimizer, 
    WorkloadRequirement, 
    OptimizationStrategy, 
    OptimizationResult
)
from eval.run import run_experiment, EvalResult

@dataclass
class RoutingRequest:
    workload_type: str  # "train_small", "train_large", "infer_llm", "batch_processing"
    gpu_type: str       # "A100-80GB", "V100-32GB", "RTX-4090"
    min_gpus: int
    max_gpus: int
    duration_hours: float
    deadline_hours: Optional[float] = None
    budget_limit: Optional[float] = None
    reliability_requirement: float = 0.90
    constitutional_required: bool = True
    latency_sensitive: bool = False
    optimization_strategy: OptimizationStrategy = OptimizationStrategy.CONSTITUTIONAL

@dataclass 
class RoutingResult:
    primary_provider: str
    backup_providers: List[str]
    estimated_cost: float
    estimated_savings: float
    savings_percentage: float
    reliability_score: float
    constitutional_compliance: float
    routing_reasoning: str
    optimization_result: OptimizationResult
    evaluation_results: List[EvalResult]

class IntelligentRouter:
    """Routes workloads to optimal providers using cost optimization and evaluation"""
    
    def __init__(self):
        self.optimizer = ConstitutionalCostOptimizer()
        self.logger = logging.getLogger(__name__)
        
        # Provider mapping from optimization to evaluation names
        self.provider_map = {
            "aws_on_demand": "aws",
            "aws_spot": "aws_spot", 
            "gcp_on_demand": "gcp",
            "azure_on_demand": "azure",
            "marketplace_a": "marketplace",
            "marketplace_b": "marketplace", 
            "constitutional_ai": "constitutional"
        }
        
        # Region mapping for evaluation
        self.region_map = {
            "aws_on_demand": "us-east-1",
            "aws_spot": "us-east-1",
            "gcp_on_demand": "us-central1", 
            "azure_on_demand": "eastus",
            "marketplace_a": "distributed",
            "marketplace_b": "distributed",
            "constitutional_ai": "optimized"
        }

    def route_workload(self, request: RoutingRequest, 
                      seed: int = 42, replicas: int = 3) -> RoutingResult:
        """
        Route workload to optimal provider using constitutional optimization
        
        Args:
            request: Workload routing request
            seed: Random seed for reproducible routing
            replicas: Number of evaluation replicas to run
        
        Returns:
            RoutingResult with provider selection and evaluation data
        """
        
        # Convert routing request to workload requirement
        workload = WorkloadRequirement(
            gpu_type=request.gpu_type,
            min_gpus=request.min_gpus,
            max_gpus=request.max_gpus,
            duration_hours=request.duration_hours,
            deadline_hours=request.deadline_hours,
            budget_limit=request.budget_limit,
            reliability_requirement=request.reliability_requirement,
            constitutional_required=request.constitutional_required,
            latency_sensitive=request.latency_sensitive
        )
        
        # Run optimization to find best provider
        optimization_result = self.optimizer.optimize_workload(
            workload, request.optimization_strategy
        )
        
        # Get selected providers
        selected_providers = optimization_result.selected_providers
        primary_provider = selected_providers[0]
        
        # Evaluate selected providers with multiple replicas
        evaluation_results = []
        for provider_option in selected_providers[:3]:  # Limit to top 3
            eval_provider = self.provider_map.get(provider_option.provider)
            eval_region = self.region_map.get(provider_option.provider, "us-east-1")
            
            if eval_provider:
                for replica in range(replicas):
                    try:
                        eval_result = run_experiment(
                            provider=eval_provider,
                            workload=request.workload_type, 
                            region=eval_region,
                            gpu=request.gpu_type,
                            seed=seed + replica,
                            replica_id=replica
                        )
                        evaluation_results.append(eval_result)
                    except Exception as e:
                        self.logger.warning(f"Evaluation failed for {eval_provider}: {e}")
        
        # Generate backup providers (exclude primary)
        all_providers = list(self.provider_map.values())
        backup_providers = [p for p in all_providers 
                          if p != self.provider_map.get(primary_provider.provider)]
        
        # Create routing reasoning
        routing_reasoning = self._generate_routing_reasoning(
            request, primary_provider, optimization_result
        )
        
        return RoutingResult(
            primary_provider=primary_provider.provider,
            backup_providers=backup_providers[:2],  # Top 2 backups
            estimated_cost=optimization_result.total_cost,
            estimated_savings=optimization_result.estimated_savings,
            savings_percentage=optimization_result.savings_percentage,
            reliability_score=optimization_result.reliability_score,
            constitutional_compliance=optimization_result.constitutional_compliance,
            routing_reasoning=routing_reasoning,
            optimization_result=optimization_result,
            evaluation_results=evaluation_results
        )

    def _generate_routing_reasoning(self, request: RoutingRequest, 
                                  primary_provider, optimization_result: OptimizationResult) -> str:
        """Generate human-readable routing reasoning"""
        
        workload_desc = self._describe_workload(request)
        provider_desc = f"{primary_provider.provider} ({primary_provider.region})"
        
        reasoning = f"Routed {workload_desc} to {provider_desc}. "
        reasoning += f"Cost: ${optimization_result.total_cost:.2f} "
        reasoning += f"({optimization_result.savings_percentage:+.1f}% vs baseline). "
        reasoning += f"Reliability: {optimization_result.reliability_score:.1%}, "
        reasoning += f"Constitutional: {optimization_result.constitutional_compliance:.1%}. "
        reasoning += optimization_result.reasoning
        
        return reasoning

    def _describe_workload(self, request: RoutingRequest) -> str:
        """Generate workload description for reasoning"""
        desc = f"{request.min_gpus}x {request.gpu_type} {request.workload_type}"
        desc += f" ({request.duration_hours}h duration)"
        
        if request.budget_limit:
            desc += f", ${request.budget_limit:.0f} budget"
        if request.deadline_hours:
            desc += f", {request.deadline_hours}h deadline"
            
        return desc

    def compare_routing_strategies(self, request: RoutingRequest) -> Dict[str, RoutingResult]:
        """Compare all routing strategies for a workload"""
        results = {}
        
        for strategy in OptimizationStrategy:
            try:
                strategy_request = RoutingRequest(
                    workload_type=request.workload_type,
                    gpu_type=request.gpu_type,
                    min_gpus=request.min_gpus,
                    max_gpus=request.max_gpus,
                    duration_hours=request.duration_hours,
                    deadline_hours=request.deadline_hours,
                    budget_limit=request.budget_limit,
                    reliability_requirement=request.reliability_requirement,
                    constitutional_required=request.constitutional_required,
                    latency_sensitive=request.latency_sensitive,
                    optimization_strategy=strategy
                )
                
                result = self.route_workload(strategy_request, replicas=1)
                results[strategy.value] = result
                
            except Exception as e:
                results[strategy.value] = {"error": str(e)}
        
        return results

    def batch_route(self, requests: List[RoutingRequest]) -> List[RoutingResult]:
        """Route multiple workloads efficiently"""
        return [self.route_workload(request) for request in requests]

def main():
    """Demo the intelligent routing system"""
    router = IntelligentRouter()
    
    # Example routing requests
    requests = [
        RoutingRequest(
            workload_type="train_large",
            gpu_type="A100-80GB", 
            min_gpus=1,
            max_gpus=4,
            duration_hours=24.0,
            budget_limit=800.0,
            reliability_requirement=0.95,
            constitutional_required=True,
            optimization_strategy=OptimizationStrategy.CONSTITUTIONAL
        ),
        RoutingRequest(
            workload_type="infer_llm",
            gpu_type="A100-80GB",
            min_gpus=1, 
            max_gpus=1,
            duration_hours=0.5,
            deadline_hours=1.0,
            latency_sensitive=True,
            optimization_strategy=OptimizationStrategy.BALANCED
        )
    ]
    
    print("=== INTELLIGENT WORKLOAD ROUTING DEMO ===")
    
    for i, request in enumerate(requests, 1):
        print(f"\n--- Routing Request {i} ---")
        print(f"Workload: {request.workload_type}")
        print(f"Resources: {request.min_gpus}x {request.gpu_type}")
        print(f"Duration: {request.duration_hours}h")
        print(f"Strategy: {request.optimization_strategy.value}")
        
        result = router.route_workload(request, replicas=2)
        
        print(f"\nRouting Decision:")
        print(f"  Primary: {result.primary_provider}")
        print(f"  Backups: {', '.join(result.backup_providers)}")
        print(f"  Cost: ${result.estimated_cost:.2f}")
        print(f"  Savings: {result.savings_percentage:+.1f}%")
        print(f"  Reliability: {result.reliability_score:.1%}")
        print(f"  Constitutional: {result.constitutional_compliance:.1%}")
        print(f"  Reasoning: {result.routing_reasoning}")
        
        if result.evaluation_results:
            print(f"  Evaluations: {len(result.evaluation_results)} replicas run")
            avg_cost = sum(r.cost_per_gpu_hr_effective for r in result.evaluation_results) / len(result.evaluation_results)
            print(f"  Validated Cost: ${avg_cost:.2f}/GPU-hr")

if __name__ == "__main__":
    main()