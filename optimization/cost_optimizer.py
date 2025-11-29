#!/usr/bin/env python3
"""
Intelligent Cost Optimization Engine
Implements Constitutional AI's core value proposition: 20-40% cost savings through optimization
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum
import json
from pathlib import Path

class OptimizationStrategy(Enum):
    COST_FIRST = "cost_first"
    RELIABILITY_FIRST = "reliability_first"
    BALANCED = "balanced"
    CONSTITUTIONAL = "constitutional"

@dataclass
class ProviderOption:
    provider: str
    region: str
    gpu_type: str
    price_per_hour: float
    availability_score: float
    reliability_score: float
    latency_ms: float
    constitutional_score: float
    estimated_start_time: float

@dataclass
class WorkloadRequirement:
    gpu_type: str
    min_gpus: int
    max_gpus: int
    duration_hours: float
    deadline_hours: Optional[float]
    budget_limit: Optional[float]
    reliability_requirement: float  # 0-1 
    constitutional_required: bool
    latency_sensitive: bool

@dataclass
class OptimizationResult:
    selected_providers: List[ProviderOption]
    total_cost: float
    estimated_savings: float
    savings_percentage: float
    reliability_score: float
    constitutional_compliance: float
    optimization_strategy: OptimizationStrategy
    reasoning: str

class ConstitutionalCostOptimizer:
    """Intelligent cost optimization with constitutional governance"""
    
    def __init__(self):
        self.provider_data = self._load_provider_data()
        self.baseline_costs = self._load_baseline_costs()
    
    def _load_provider_data(self) -> List[ProviderOption]:
        """Load current provider options (in real implementation, from APIs)"""
        # Mock data - in production would come from live provider APIs
        return [
            ProviderOption("aws_on_demand", "us-east-1", "A100-80GB", 31.20, 0.95, 0.99, 50, 0.8, 5),
            ProviderOption("aws_spot", "us-east-1", "A100-80GB", 12.50, 0.70, 0.85, 120, 0.75, 15),
            ProviderOption("gcp_on_demand", "us-central1", "A100-80GB", 30.85, 0.92, 0.98, 45, 0.82, 4),
            ProviderOption("azure_on_demand", "eastus", "A100-80GB", 31.55, 0.90, 0.97, 60, 0.78, 6),
            ProviderOption("marketplace_a", "distributed", "A100-80GB", 18.50, 0.80, 0.92, 90, 0.85, 25),
            ProviderOption("marketplace_b", "distributed", "A100-80GB", 22.00, 0.85, 0.94, 75, 0.88, 20),
            ProviderOption("constitutional_ai", "optimized", "A100-80GB", 21.30, 0.95, 0.96, 65, 0.95, 10)
        ]
    
    def _load_baseline_costs(self) -> Dict[str, float]:
        """Load baseline costs for savings calculation"""
        return {
            "A100-80GB": 31.20,  # AWS on-demand baseline
            "V100-32GB": 8.32,
            "RTX-4090": 2.40
        }
    
    def optimize_workload(self, workload: WorkloadRequirement, 
                         strategy: OptimizationStrategy = OptimizationStrategy.CONSTITUTIONAL) -> OptimizationResult:
        """Main optimization function - finds best provider mix for workload"""
        
        # Filter providers by workload requirements
        eligible_providers = self._filter_eligible_providers(workload)
        
        if not eligible_providers:
            raise ValueError("No eligible providers found for workload requirements")
        
        # Apply optimization strategy
        if strategy == OptimizationStrategy.COST_FIRST:
            selected = self._optimize_cost_first(workload, eligible_providers)
        elif strategy == OptimizationStrategy.RELIABILITY_FIRST:
            selected = self._optimize_reliability_first(workload, eligible_providers)
        elif strategy == OptimizationStrategy.BALANCED:
            selected = self._optimize_balanced(workload, eligible_providers)
        else:  # CONSTITUTIONAL
            selected = self._optimize_constitutional(workload, eligible_providers)
        
        # Calculate results
        return self._calculate_optimization_result(workload, selected, strategy)
    
    def _filter_eligible_providers(self, workload: WorkloadRequirement) -> List[ProviderOption]:
        """Filter providers based on workload requirements"""
        eligible = []
        
        for provider in self.provider_data:
            # GPU type match
            if provider.gpu_type != workload.gpu_type:
                continue
            
            # Reliability requirement
            if provider.reliability_score < workload.reliability_requirement:
                continue
            
            # Constitutional requirement
            if workload.constitutional_required and provider.constitutional_score < 0.90:
                continue
            
            # Budget constraint (rough check)
            if workload.budget_limit:
                estimated_cost = provider.price_per_hour * workload.duration_hours * workload.min_gpus
                if estimated_cost > workload.budget_limit:
                    continue
            
            # Deadline constraint
            if workload.deadline_hours:
                if provider.estimated_start_time > workload.deadline_hours:
                    continue
            
            eligible.append(provider)
        
        return eligible
    
    def _optimize_cost_first(self, workload: WorkloadRequirement, 
                            providers: List[ProviderOption]) -> List[ProviderOption]:
        """Optimize purely for lowest cost"""
        # Sort by price and return cheapest that meets minimums
        sorted_providers = sorted(providers, key=lambda p: p.price_per_hour)
        
        # For simplicity, return single provider. In production, would optimize mix.
        return [sorted_providers[0]]
    
    def _optimize_reliability_first(self, workload: WorkloadRequirement,
                                   providers: List[ProviderOption]) -> List[ProviderOption]:
        """Optimize for highest reliability"""
        sorted_providers = sorted(providers, key=lambda p: p.reliability_score, reverse=True)
        return [sorted_providers[0]]
    
    def _optimize_balanced(self, workload: WorkloadRequirement,
                          providers: List[ProviderOption]) -> List[ProviderOption]:
        """Balanced optimization using weighted scoring"""
        def score_provider(p: ProviderOption) -> float:
            # Normalize cost (lower is better)
            cost_score = 1 - (p.price_per_hour / max(pr.price_per_hour for pr in providers))
            
            # Combine scores with weights
            return (cost_score * 0.4 + 
                   p.reliability_score * 0.3 + 
                   p.availability_score * 0.2 + 
                   p.constitutional_score * 0.1)
        
        scored_providers = [(p, score_provider(p)) for p in providers]
        sorted_providers = sorted(scored_providers, key=lambda x: x[1], reverse=True)
        
        return [sorted_providers[0][0]]
    
    def _optimize_constitutional(self, workload: WorkloadRequirement,
                                providers: List[ProviderOption]) -> List[ProviderOption]:
        """Constitutional optimization - our signature approach"""
        def constitutional_score(p: ProviderOption) -> float:
            # Constitutional AI scoring emphasizes governance + cost + reliability
            
            # Cost efficiency (inverse of price)
            baseline_price = self.baseline_costs.get(workload.gpu_type, 31.20)
            cost_efficiency = baseline_price / p.price_per_hour  # >1 means savings
            cost_score = min(cost_efficiency / 2.0, 1.0)  # Cap at 1.0
            
            # Reliability weighting
            reliability_weight = min(p.reliability_score * 1.2, 1.0)
            
            # Constitutional compliance bonus
            constitutional_bonus = p.constitutional_score ** 2  # Exponential benefit
            
            # Availability factor
            availability_factor = p.availability_score
            
            # Combined score with constitutional emphasis
            return (cost_score * 0.35 +           # Cost savings
                   reliability_weight * 0.25 +    # Reliability 
                   constitutional_bonus * 0.30 +  # Constitutional governance
                   availability_factor * 0.10)    # Availability
        
        scored_providers = [(p, constitutional_score(p)) for p in providers]
        sorted_providers = sorted(scored_providers, key=lambda x: x[1], reverse=True)
        
        # Constitutional optimization may select multiple providers for redundancy
        # For now, return top choice
        return [sorted_providers[0][0]]
    
    def _calculate_optimization_result(self, workload: WorkloadRequirement,
                                     selected: List[ProviderOption],
                                     strategy: OptimizationStrategy) -> OptimizationResult:
        """Calculate final optimization results and metrics"""
        
        # Calculate total cost
        total_cost = sum(p.price_per_hour * workload.duration_hours * workload.min_gpus 
                        for p in selected)
        
        # Calculate baseline cost for savings comparison
        baseline_price = self.baseline_costs.get(workload.gpu_type, 31.20)
        baseline_cost = baseline_price * workload.duration_hours * workload.min_gpus
        
        savings = baseline_cost - total_cost
        savings_pct = (savings / baseline_cost) * 100 if baseline_cost > 0 else 0
        
        # Average reliability and constitutional scores
        avg_reliability = np.mean([p.reliability_score for p in selected])
        avg_constitutional = np.mean([p.constitutional_score for p in selected])
        
        # Generate reasoning
        reasoning = self._generate_reasoning(workload, selected, strategy, savings_pct)
        
        return OptimizationResult(
            selected_providers=selected,
            total_cost=total_cost,
            estimated_savings=savings,
            savings_percentage=savings_pct,
            reliability_score=avg_reliability,
            constitutional_compliance=avg_constitutional,
            optimization_strategy=strategy,
            reasoning=reasoning
        )
    
    def _generate_reasoning(self, workload: WorkloadRequirement, 
                           selected: List[ProviderOption],
                           strategy: OptimizationStrategy, savings_pct: float) -> str:
        """Generate human-readable reasoning for optimization choice"""
        
        provider_names = [p.provider for p in selected]
        
        if strategy == OptimizationStrategy.COST_FIRST:
            return f"Selected {', '.join(provider_names)} for maximum cost savings of {savings_pct:.1f}%. " \
                   f"This option prioritizes lowest price while meeting minimum reliability requirements."
        
        elif strategy == OptimizationStrategy.RELIABILITY_FIRST:
            rel_score = selected[0].reliability_score
            return f"Selected {', '.join(provider_names)} for maximum reliability ({rel_score:.1%} uptime). " \
                   f"Savings of {savings_pct:.1f}% achieved while prioritizing service reliability."
        
        elif strategy == OptimizationStrategy.BALANCED:
            return f"Selected {', '.join(provider_names)} using balanced optimization. " \
                   f"Achieves {savings_pct:.1f}% cost savings while maintaining good reliability and availability."
        
        else:  # CONSTITUTIONAL
            const_score = selected[0].constitutional_score
            return f"Selected {', '.join(provider_names)} using Constitutional AI optimization. " \
                   f"Delivers {savings_pct:.1f}% cost savings with {const_score:.1%} constitutional compliance. " \
                   f"This choice balances cost efficiency, reliability, and ethical governance principles."
    
    def compare_strategies(self, workload: WorkloadRequirement) -> Dict[str, OptimizationResult]:
        """Compare all optimization strategies for a workload"""
        results = {}
        
        for strategy in OptimizationStrategy:
            try:
                result = self.optimize_workload(workload, strategy)
                results[strategy.value] = result
            except Exception as e:
                results[strategy.value] = {"error": str(e)}
        
        return results
    
    def batch_optimize(self, workloads: List[WorkloadRequirement]) -> List[OptimizationResult]:
        """Optimize multiple workloads efficiently"""
        return [self.optimize_workload(w, OptimizationStrategy.CONSTITUTIONAL) for w in workloads]

def main():
    """Demo the cost optimization engine"""
    optimizer = ConstitutionalCostOptimizer()
    
    # Example workload
    workload = WorkloadRequirement(
        gpu_type="A100-80GB",
        min_gpus=1,
        max_gpus=4,
        duration_hours=8.0,
        deadline_hours=None,
        budget_limit=None,
        reliability_requirement=0.90,
        constitutional_required=True,
        latency_sensitive=False
    )
    
    print("=== CONSTITUTIONAL COST OPTIMIZATION DEMO ===")
    print(f"Workload: {workload.min_gpus}x {workload.gpu_type} for {workload.duration_hours} hours")
    print(f"Requirements: {workload.reliability_requirement:.0%} reliability, Constitutional governance required")
    print()
    
    # Compare all strategies
    results = optimizer.compare_strategies(workload)
    
    for strategy, result in results.items():
        if isinstance(result, dict) and "error" in result:
            print(f"{strategy.upper()}: Error - {result['error']}")
        else:
            print(f"{strategy.upper()}:")
            print(f"  Provider: {result.selected_providers[0].provider}")
            print(f"  Cost: ${result.total_cost:.2f} (${result.estimated_savings:+.2f} vs baseline)")
            print(f"  Savings: {result.savings_percentage:+.1f}%")
            print(f"  Reliability: {result.reliability_score:.1%}")
            print(f"  Constitutional: {result.constitutional_compliance:.1%}")
            print(f"  Reasoning: {result.reasoning}")
            print()

if __name__ == "__main__":
    main()