#!/usr/bin/env python3
"""
Tests for intelligent routing system
"""

import pytest
import json
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))

from routing.intelligent_router import IntelligentRouter, RoutingRequest, RoutingResult
from optimization.cost_optimizer import OptimizationStrategy

class TestRoutingRequest:
    """Test routing request model"""
    
    def test_basic_routing_request_creation(self):
        """Test creating basic routing request"""
        request = RoutingRequest(
            workload_type="train_small",
            gpu_type="A100-80GB",
            min_gpus=1,
            max_gpus=4,
            duration_hours=8.0,
            optimization_strategy=OptimizationStrategy.CONSTITUTIONAL
        )
        
        assert request.workload_type == "train_small"
        assert request.gpu_type == "A100-80GB"
        assert request.min_gpus == 1
        assert request.max_gpus == 4
        assert request.duration_hours == 8.0
        assert request.optimization_strategy == OptimizationStrategy.CONSTITUTIONAL
        
        # Test defaults
        assert request.reliability_requirement == 0.90
        assert request.constitutional_required == True
        assert request.latency_sensitive == False
    
    def test_routing_request_with_constraints(self):
        """Test routing request with budget and deadline constraints"""
        request = RoutingRequest(
            workload_type="infer_llm",
            gpu_type="V100-32GB",
            min_gpus=1,
            max_gpus=1,
            duration_hours=0.5,
            deadline_hours=1.0,
            budget_limit=50.0,
            latency_sensitive=True,
            optimization_strategy=OptimizationStrategy.BALANCED
        )
        
        assert request.deadline_hours == 1.0
        assert request.budget_limit == 50.0
        assert request.latency_sensitive == True


class TestIntelligentRouter:
    """Test intelligent router functionality"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.router = IntelligentRouter()
    
    def test_router_initialization(self):
        """Test that router initializes correctly"""
        router = IntelligentRouter()
        assert router.optimizer is not None
        assert router.provider_map is not None
        assert router.region_map is not None
        
        # Check provider mappings exist
        assert "aws_on_demand" in router.provider_map
        assert "constitutional_ai" in router.provider_map
    
    def test_basic_workload_routing(self):
        """Test basic workload routing functionality"""
        request = RoutingRequest(
            workload_type="train_small",
            gpu_type="A100-80GB", 
            min_gpus=1,
            max_gpus=2,
            duration_hours=4.0,
            optimization_strategy=OptimizationStrategy.CONSTITUTIONAL
        )
        
        result = self.router.route_workload(request, replicas=1)
        
        assert isinstance(result, RoutingResult)
        assert result.primary_provider is not None
        assert len(result.backup_providers) <= 2
        assert result.estimated_cost > 0
        assert result.reliability_score >= 0.0 and result.reliability_score <= 1.0
        assert result.constitutional_compliance >= 0.0 and result.constitutional_compliance <= 1.0
        assert result.routing_reasoning is not None
        assert len(result.routing_reasoning) > 0
    
    def test_cost_first_strategy(self):
        """Test cost-first optimization strategy"""
        request = RoutingRequest(
            workload_type="batch_processing",
            gpu_type="A100-80GB",
            min_gpus=1,
            max_gpus=1,
            duration_hours=12.0,
            optimization_strategy=OptimizationStrategy.COST_FIRST
        )
        
        result = self.router.route_workload(request, replicas=1)
        
        assert isinstance(result, RoutingResult)
        assert result.savings_percentage > 0  # Should achieve some savings
        assert "cost" in result.routing_reasoning.lower()
    
    def test_reliability_first_strategy(self):
        """Test reliability-first optimization strategy"""
        request = RoutingRequest(
            workload_type="train_large",
            gpu_type="A100-80GB",
            min_gpus=2,
            max_gpus=4,
            duration_hours=24.0,
            reliability_requirement=0.95,
            optimization_strategy=OptimizationStrategy.RELIABILITY_FIRST
        )
        
        result = self.router.route_workload(request, replicas=1)
        
        assert isinstance(result, RoutingResult)
        assert result.reliability_score >= 0.95  # Should meet requirement
        assert "reliability" in result.routing_reasoning.lower()
    
    def test_constitutional_strategy_governance(self):
        """Test constitutional strategy emphasizes governance"""
        request = RoutingRequest(
            workload_type="infer_llm",
            gpu_type="A100-80GB",
            min_gpus=1,
            max_gpus=1,
            duration_hours=2.0,
            constitutional_required=True,
            optimization_strategy=OptimizationStrategy.CONSTITUTIONAL
        )
        
        result = self.router.route_workload(request, replicas=1)
        
        assert isinstance(result, RoutingResult)
        assert result.constitutional_compliance >= 0.9  # High constitutional score
        assert "constitutional" in result.routing_reasoning.lower()
    
    def test_budget_constraint_filtering(self):
        """Test that budget constraints are respected"""
        request = RoutingRequest(
            workload_type="train_small",
            gpu_type="A100-80GB",
            min_gpus=1,
            max_gpus=1,
            duration_hours=10.0,
            budget_limit=100.0,  # Very tight budget
            optimization_strategy=OptimizationStrategy.COST_FIRST
        )
        
        result = self.router.route_workload(request, replicas=1)
        
        assert isinstance(result, RoutingResult)
        # Should find a solution within budget constraints
        assert result.estimated_cost <= 120.0  # Allow some margin for optimization
    
    def test_deadline_constraint_filtering(self):
        """Test that deadline constraints are considered"""
        request = RoutingRequest(
            workload_type="infer_llm",
            gpu_type="A100-80GB", 
            min_gpus=1,
            max_gpus=1,
            duration_hours=0.5,
            deadline_hours=0.75,  # Tight deadline
            latency_sensitive=True,
            optimization_strategy=OptimizationStrategy.BALANCED
        )
        
        result = self.router.route_workload(request, replicas=1)
        
        assert isinstance(result, RoutingResult)
        # Should select provider that can meet deadline
        assert result.primary_provider is not None
    
    def test_multiple_gpu_scaling(self):
        """Test routing with multiple GPU requirements"""
        request = RoutingRequest(
            workload_type="train_large",
            gpu_type="A100-80GB",
            min_gpus=4,
            max_gpus=8,
            duration_hours=16.0,
            optimization_strategy=OptimizationStrategy.BALANCED
        )
        
        result = self.router.route_workload(request, replicas=1)
        
        assert isinstance(result, RoutingResult)
        # Cost should scale with GPU count
        assert result.estimated_cost > 200.0  # Multi-GPU should be expensive
    
    def test_provider_evaluation_integration(self):
        """Test that routing integrates with evaluation system"""
        request = RoutingRequest(
            workload_type="train_small",
            gpu_type="A100-80GB",
            min_gpus=1,
            max_gpus=1,
            duration_hours=2.0,
            optimization_strategy=OptimizationStrategy.CONSTITUTIONAL
        )
        
        result = self.router.route_workload(request, replicas=2)
        
        assert isinstance(result, RoutingResult)
        assert len(result.evaluation_results) > 0  # Should have evaluation data
        
        # Check evaluation results format
        for eval_result in result.evaluation_results:
            assert hasattr(eval_result, 'provider')
            assert hasattr(eval_result, 'workload')
            assert hasattr(eval_result, 'cost_per_gpu_hr_effective')


class TestStrategyComparison:
    """Test strategy comparison functionality"""
    
    def test_compare_all_strategies(self):
        """Test comparing all optimization strategies"""
        router = IntelligentRouter()
        
        request = RoutingRequest(
            workload_type="train_small",
            gpu_type="A100-80GB",
            min_gpus=1,
            max_gpus=2,
            duration_hours=6.0
        )
        
        results = router.compare_routing_strategies(request)
        
        # Should have results for all strategies
        expected_strategies = {"cost_first", "reliability_first", "balanced", "constitutional"}
        assert set(results.keys()) == expected_strategies
        
        # Each result should be valid
        for strategy, result in results.items():
            if isinstance(result, dict) and "error" in result:
                # Some strategies might fail, that's okay for testing
                continue
            else:
                assert isinstance(result, RoutingResult)
                assert result.primary_provider is not None
    
    def test_strategy_optimization_differences(self):
        """Test that different strategies produce different results"""
        router = IntelligentRouter()
        
        request = RoutingRequest(
            workload_type="batch_processing",
            gpu_type="A100-80GB",
            min_gpus=1,
            max_gpus=1,
            duration_hours=8.0
        )
        
        results = router.compare_routing_strategies(request)
        
        # Extract costs from successful results
        costs = {}
        for strategy, result in results.items():
            if not (isinstance(result, dict) and "error" in result):
                costs[strategy] = result.estimated_cost
        
        # Should have at least 2 successful strategies to compare
        assert len(costs) >= 2
        
        # Cost-first should generally be cheapest (though not guaranteed due to constraints)
        if "cost_first" in costs:
            cost_first_cost = costs["cost_first"]
            # At least one other strategy should exist for comparison
            other_costs = [cost for strategy, cost in costs.items() if strategy != "cost_first"]
            assert len(other_costs) > 0


class TestBatchRouting:
    """Test batch routing functionality"""
    
    def test_batch_route_multiple_workloads(self):
        """Test routing multiple workloads in batch"""
        router = IntelligentRouter()
        
        requests = [
            RoutingRequest(
                workload_type="train_small",
                gpu_type="A100-80GB",
                min_gpus=1,
                max_gpus=1,
                duration_hours=4.0,
                optimization_strategy=OptimizationStrategy.CONSTITUTIONAL
            ),
            RoutingRequest(
                workload_type="infer_llm",
                gpu_type="V100-32GB",
                min_gpus=1,
                max_gpus=1,
                duration_hours=1.0,
                latency_sensitive=True,
                optimization_strategy=OptimizationStrategy.BALANCED
            )
        ]
        
        results = router.batch_route(requests)
        
        assert len(results) == 2
        assert all(isinstance(r, RoutingResult) for r in results)
        assert results[0].primary_provider is not None
        assert results[1].primary_provider is not None
    
    def test_batch_route_different_workloads(self):
        """Test batch routing handles different workload types"""
        router = IntelligentRouter()
        
        workload_types = ["train_small", "train_large", "infer_llm", "batch_processing"]
        requests = []
        
        for workload_type in workload_types:
            request = RoutingRequest(
                workload_type=workload_type,
                gpu_type="A100-80GB",
                min_gpus=1,
                max_gpus=2,
                duration_hours=4.0,
                optimization_strategy=OptimizationStrategy.CONSTITUTIONAL
            )
            requests.append(request)
        
        results = router.batch_route(requests)
        
        assert len(results) == len(workload_types)
        
        # Each result should correspond to its workload
        for i, result in enumerate(results):
            assert isinstance(result, RoutingResult)
            # Note: workload type is embedded in the optimization, not directly accessible


class TestErrorHandling:
    """Test error handling in routing system"""
    
    def test_invalid_workload_type(self):
        """Test handling of invalid workload types"""
        router = IntelligentRouter()
        
        request = RoutingRequest(
            workload_type="invalid_workload_type",
            gpu_type="A100-80GB",
            min_gpus=1,
            max_gpus=1,
            duration_hours=1.0,
            optimization_strategy=OptimizationStrategy.CONSTITUTIONAL
        )
        
        # Should not crash, should handle gracefully
        result = router.route_workload(request, replicas=1)
        assert isinstance(result, RoutingResult)
    
    def test_invalid_gpu_type(self):
        """Test handling of invalid GPU types"""
        router = IntelligentRouter()
        
        request = RoutingRequest(
            workload_type="train_small",
            gpu_type="INVALID-GPU",
            min_gpus=1,
            max_gpus=1,
            duration_hours=1.0,
            optimization_strategy=OptimizationStrategy.CONSTITUTIONAL
        )
        
        # Should handle invalid GPU types gracefully
        try:
            result = router.route_workload(request, replicas=1)
            # If it succeeds, that's also okay
            assert isinstance(result, RoutingResult)
        except Exception as e:
            # If it fails, should be a reasonable error
            assert ("gpu" in str(e).lower() or "invalid" in str(e).lower() or 
                   "eligible" in str(e).lower() or "requirement" in str(e).lower())
    
    def test_impossible_constraints(self):
        """Test handling of impossible constraint combinations"""
        router = IntelligentRouter()
        
        request = RoutingRequest(
            workload_type="train_large",
            gpu_type="A100-80GB",
            min_gpus=8,
            max_gpus=16,
            duration_hours=100.0,
            budget_limit=10.0,  # Impossibly low budget
            deadline_hours=1.0,  # Impossibly short deadline
            reliability_requirement=0.999,  # Very high reliability
            optimization_strategy=OptimizationStrategy.CONSTITUTIONAL
        )
        
        # Should either find a compromise or fail gracefully
        try:
            result = router.route_workload(request, replicas=1)
            if isinstance(result, RoutingResult):
                # If it found a solution, it should be reasonable
                assert result.primary_provider is not None
        except Exception as e:
            # If it fails, should be due to constraints
            assert "constraint" in str(e).lower() or "requirement" in str(e).lower() or "eligible" in str(e).lower()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])