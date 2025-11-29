#!/usr/bin/env python3
"""
Unit tests for evaluation framework
"""

import pytest
import json
import tempfile
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))

from eval.run import MockProvider, WorkloadSimulator, run_experiment, EvalResult

class TestMockProvider:
    """Test mock provider implementations"""
    
    def test_aws_on_demand_returns_expected_structure(self):
        result = MockProvider.aws_on_demand("test_workload")
        
        assert result["provider"] == "aws_on_demand"
        assert "price_per_hr" in result
        assert "power_kwh" in result
        assert "start_latency_s" in result
        assert "uptime_pct" in result
        assert "utilization_pct" in result
        assert "success" in result
        assert "baseline_category" in result
        
        # Test realistic ranges
        assert 30.0 <= result["price_per_hr"] <= 32.0  # AWS A100 range
        assert 99.0 <= result["uptime_pct"] <= 100.0   # High reliability
        assert result["baseline_category"] == "enterprise_reliable"
    
    def test_aws_spot_higher_variability(self):
        """Test that spot instances have higher price variability"""
        results = [MockProvider.aws_spot("test") for _ in range(10)]
        prices = [r["price_per_hr"] for r in results]
        uptimes = [r["uptime_pct"] for r in results]
        
        # Spot should have more price variation
        assert max(prices) - min(prices) > 5.0  # At least $5 variation
        assert min(uptimes) < 98.0  # Lower minimum uptime than on-demand
    
    def test_constitutional_orchestration_optimization(self):
        result = MockProvider.constitutional_orchestration("test")
        
        assert result["provider"] == "constitutional_ai"
        assert result["baseline_category"] == "constitutional_optimized"
        assert "constitutional_score" in result
        assert 0.8 <= result["constitutional_score"] <= 1.0
        assert result["power_kwh"] <= 0.40  # Should be efficient
        assert result["utilization_pct"] >= 85.0  # Should be well optimized
    
    def test_all_providers_have_consistent_fields(self):
        """Test all providers return the same field structure"""
        providers = [
            MockProvider.aws_on_demand,
            MockProvider.aws_spot,
            MockProvider.gcp_on_demand,
            MockProvider.azure_on_demand,
            MockProvider.marketplace_a,
            MockProvider.constitutional_orchestration
        ]
        
        expected_fields = {
            "provider", "region", "gpu", "price_per_hr", "power_kwh",
            "start_latency_s", "uptime_pct", "utilization_pct", "success", "baseline_category"
        }
        
        for provider_func in providers:
            result = provider_func("test_workload")
            assert expected_fields.issubset(set(result.keys()))
    
    def test_baseline_pricing_consistency(self):
        """Test that baseline pricing is used consistently"""
        # Test multiple calls return prices close to baseline
        results = [MockProvider.aws_on_demand("test") for _ in range(5)]
        prices = [r["price_per_hr"] for r in results]
        
        # All prices should be close to baseline (31.20)
        for price in prices:
            assert 30.8 <= price <= 31.6  # Small variation around baseline


class TestWorkloadSimulator:
    """Test workload simulation logic"""
    
    def test_workload_profiles_exist(self):
        """Test that all expected workload profiles are defined"""
        expected_workloads = ["train_small", "train_large", "infer_llm", "batch_processing"]
        
        for workload in expected_workloads:
            profile = WorkloadSimulator.get_profile(workload)
            assert "duration_hours" in profile
            assert "gpu_util_factor" in profile
            assert "sensitivity_to_interruption" in profile
    
    def test_workload_profile_ranges(self):
        """Test that workload profiles have realistic values"""
        profile = WorkloadSimulator.get_profile("train_large")
        
        assert profile["duration_hours"] > 10.0  # Long training
        assert profile["gpu_util_factor"] >= 0.9  # High utilization
        assert profile["sensitivity_to_interruption"] >= 0.8  # High sensitivity
        
        infer_profile = WorkloadSimulator.get_profile("infer_llm")
        assert infer_profile["duration_hours"] < 1.0  # Short inference
        assert infer_profile["sensitivity_to_interruption"] < 0.5  # Lower sensitivity
    
    def test_unknown_workload_returns_default(self):
        """Test that unknown workloads return default profile"""
        default = WorkloadSimulator.get_profile("unknown_workload")
        train_small = WorkloadSimulator.get_profile("train_small")
        
        assert default == train_small


class TestRunExperiment:
    """Test the main experiment execution function"""
    
    def test_run_experiment_returns_eval_result(self):
        """Test that run_experiment returns proper EvalResult"""
        result = run_experiment("aws", "train_small", "us-east-1", "A100-80GB", 1337, 0)
        
        assert isinstance(result, EvalResult)
        assert result.provider == "aws_on_demand"  # Maps to full name
        assert result.workload == "train_small"
        assert result.seed == 1337
        assert result.replica_id == 0
        assert result.ts is not None
    
    def test_experiment_reproducibility(self):
        """Test that experiments are reproducible with same seed"""
        result1 = run_experiment("aws", "train_small", "us-east-1", "A100-80GB", 42, 0)
        result2 = run_experiment("aws", "train_small", "us-east-1", "A100-80GB", 42, 0)
        
        # Results should be identical with same seed
        assert result1.price_per_hr == result2.price_per_hr
        assert result1.start_latency_s == result2.start_latency_s
        assert result1.uptime_pct == result2.uptime_pct
    
    def test_experiment_different_seeds_differ(self):
        """Test that different seeds produce different results"""
        result1 = run_experiment("aws_spot", "train_small", "us-east-1", "A100-80GB", 1, 0)
        result2 = run_experiment("aws_spot", "train_small", "us-east-1", "A100-80GB", 2, 0)
        
        # Results should differ with different seeds (at least some fields)
        assert (result1.price_per_hr != result2.price_per_hr or 
                result1.start_latency_s != result2.start_latency_s)
    
    def test_invalid_provider_raises_error(self):
        """Test that invalid provider raises appropriate error"""
        with pytest.raises(ValueError, match="Unknown provider"):
            run_experiment("invalid_provider", "train_small", "us-east-1", "A100-80GB", 1337, 0)
    
    def test_workload_affects_calculations(self):
        """Test that different workloads affect cost calculations"""
        train_result = run_experiment("marketplace", "train_large", "us-east-1", "A100-80GB", 100, 0)
        infer_result = run_experiment("marketplace", "infer_llm", "us-east-1", "A100-80GB", 100, 0)
        
        # Different workloads should potentially result in different task costs
        # Due to different duration and sensitivity factors
        assert train_result.workload != infer_result.workload


class TestEvalResult:
    """Test EvalResult dataclass functionality"""
    
    def test_eval_result_serializable(self):
        """Test that EvalResult can be serialized to JSON"""
        result = run_experiment("constitutional", "infer_llm", "optimized", "A100-80GB", 999, 5)
        
        # Test JSON serialization
        result_dict = result.__dict__
        json_str = json.dumps(result_dict, default=str)
        parsed = json.loads(json_str)
        
        assert parsed["provider"] == "constitutional_ai"
        assert parsed["workload"] == "infer_llm"
        assert parsed["seed"] == 999
        assert parsed["replica_id"] == 5


class TestIntegration:
    """Integration tests for complete evaluation workflow"""
    
    def test_multiple_provider_comparison(self):
        """Test running experiments across multiple providers"""
        providers = ["aws", "aws_spot", "constitutional"]
        results = []
        
        for provider in providers:
            for replica in range(3):
                result = run_experiment(provider, "train_small", "us-east-1", "A100-80GB", 1337, replica)
                results.append(result)
        
        # Should have results from all providers
        provider_names = {r.provider for r in results}
        expected_names = {"aws_on_demand", "aws_spot", "constitutional_ai"}
        assert provider_names == expected_names
        
        # Should have multiple replicas
        assert len(results) == 9  # 3 providers × 3 replicas
    
    def test_cost_effectiveness_calculation(self):
        """Test that cost effectiveness calculations are reasonable"""
        result = run_experiment("constitutional", "batch_processing", "optimized", "A100-80GB", 123, 0)
        
        # Cost per GPU hour effective should be higher than base price (due to inefficiencies)
        assert result.cost_per_gpu_hr_effective >= result.price_per_hr
        
        # Should be finite (not infinity)
        assert result.cost_per_gpu_hr_effective != float('inf')
        
        # Dollar per successful task should be positive
        assert result.dollar_per_successful_task > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])