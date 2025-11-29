#!/usr/bin/env python3
"""
Statistical Analysis for Constitutional Compute Evaluation

Provides confidence intervals, statistical significance testing, and baseline comparisons
"""

import json
import numpy as np
import pandas as pd
from pathlib import Path
from typing import List, Dict, Any, Tuple
from dataclasses import dataclass
from scipy import stats
import argparse

@dataclass
class StatisticalResult:
    metric: str
    provider_a: str
    provider_b: str
    mean_a: float
    mean_b: float
    diff: float
    diff_pct: float
    ci_lower: float
    ci_upper: float
    p_value: float
    significant: bool
    effect_size: float

class StatisticalAnalyzer:
    """Analyze experimental results with statistical rigor"""
    
    def __init__(self, alpha: float = 0.05):
        self.alpha = alpha  # Significance level
    
    def load_results(self, filepath: Path) -> pd.DataFrame:
        """Load JSONL results into DataFrame"""
        data = []
        with open(filepath, 'r') as f:
            for line in f:
                if line.strip():
                    data.append(json.loads(line))
        return pd.DataFrame(data)
    
    def calculate_confidence_interval(self, data: np.ndarray, confidence: float = 0.95) -> Tuple[float, float]:
        """Calculate confidence interval for mean"""
        n = len(data)
        mean = np.mean(data)
        sem = stats.sem(data)  # Standard error of mean
        h = sem * stats.t.ppf((1 + confidence) / 2, n - 1)
        return mean - h, mean + h
    
    def compare_providers(self, df: pd.DataFrame, metric: str, provider_a: str, provider_b: str, 
                         confidence: float = 0.95) -> StatisticalResult:
        """Compare two providers on a specific metric"""
        
        # Filter data
        data_a = df[df['provider'] == provider_a][metric].dropna()
        data_b = df[df['provider'] == provider_b][metric].dropna()
        
        if len(data_a) == 0 or len(data_b) == 0:
            raise ValueError(f"Insufficient data for providers {provider_a} or {provider_b}")
        
        # Basic statistics
        mean_a = np.mean(data_a)
        mean_b = np.mean(data_b)
        diff = mean_b - mean_a
        diff_pct = (diff / mean_a) * 100 if mean_a != 0 else 0
        
        # Confidence interval for difference
        pooled_se = np.sqrt((np.var(data_a, ddof=1) / len(data_a)) + (np.var(data_b, ddof=1) / len(data_b)))
        df_welch = ((np.var(data_a, ddof=1) / len(data_a)) + (np.var(data_b, ddof=1) / len(data_b)))**2 / \
                   (((np.var(data_a, ddof=1) / len(data_a))**2 / (len(data_a) - 1)) + 
                    ((np.var(data_b, ddof=1) / len(data_b))**2 / (len(data_b) - 1)))
        
        t_crit = stats.t.ppf((1 + confidence) / 2, df_welch)
        margin_error = t_crit * pooled_se
        ci_lower = diff - margin_error
        ci_upper = diff + margin_error
        
        # T-test for significance
        t_stat, p_value = stats.ttest_ind(data_a, data_b, equal_var=False)  # Welch's t-test
        significant = p_value < self.alpha
        
        # Effect size (Cohen's d)
        pooled_std = np.sqrt(((len(data_a) - 1) * np.var(data_a, ddof=1) + 
                             (len(data_b) - 1) * np.var(data_b, ddof=1)) / 
                            (len(data_a) + len(data_b) - 2))
        effect_size = diff / pooled_std if pooled_std != 0 else 0
        
        return StatisticalResult(
            metric=metric,
            provider_a=provider_a,
            provider_b=provider_b,
            mean_a=mean_a,
            mean_b=mean_b,
            diff=diff,
            diff_pct=diff_pct,
            ci_lower=ci_lower,
            ci_upper=ci_upper,
            p_value=p_value,
            significant=significant,
            effect_size=effect_size
        )
    
    def baseline_analysis(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Comprehensive baseline analysis against key providers"""
        
        results = {}
        key_metrics = ['price_per_hr', 'cost_per_gpu_hr_effective', 'start_latency_s', 'uptime_pct']
        
        # Define baseline comparisons
        comparisons = [
            ("constitutional", "aws_on_demand"),
            ("constitutional", "aws_spot"),
            ("constitutional", "gcp_on_demand"),
            ("marketplace", "aws_on_demand"),
            ("aws_spot", "aws_on_demand")
        ]
        
        for test_provider, baseline_provider in comparisons:
            comparison_key = f"{test_provider}_vs_{baseline_provider}"
            results[comparison_key] = {}
            
            for metric in key_metrics:
                try:
                    result = self.compare_providers(df, metric, baseline_provider, test_provider)
                    results[comparison_key][metric] = {
                        'mean_baseline': result.mean_a,
                        'mean_test': result.mean_b,
                        'improvement': result.diff,
                        'improvement_pct': result.diff_pct,
                        'ci_95': [result.ci_lower, result.ci_upper],
                        'p_value': result.p_value,
                        'significant': result.significant,
                        'effect_size': result.effect_size
                    }
                except (ValueError, KeyError) as e:
                    results[comparison_key][metric] = {'error': str(e)}
        
        return results
    
    def provider_summary_stats(self, df: pd.DataFrame) -> pd.DataFrame:
        """Generate summary statistics by provider"""
        
        metrics = ['price_per_hr', 'cost_per_gpu_hr_effective', 'start_latency_s', 'uptime_pct', 'utilization_pct']
        
        summary = []
        for provider in df['provider'].unique():
            provider_data = df[df['provider'] == provider]
            
            provider_stats = {'provider': provider, 'n_samples': len(provider_data)}
            
            for metric in metrics:
                if metric in provider_data.columns:
                    data = provider_data[metric].dropna()
                    if len(data) > 0:
                        mean_val = np.mean(data)
                        ci_lower, ci_upper = self.calculate_confidence_interval(data)
                        provider_stats.update({
                            f'{metric}_mean': mean_val,
                            f'{metric}_std': np.std(data, ddof=1),
                            f'{metric}_ci_lower': ci_lower,
                            f'{metric}_ci_upper': ci_upper
                        })
            
            summary.append(provider_stats)
        
        return pd.DataFrame(summary)
    
    def cost_savings_analysis(self, df: pd.DataFrame, baseline_provider: str = "aws_on_demand") -> Dict[str, Any]:
        """Analyze cost savings vs baseline with statistical significance"""
        
        baseline_data = df[df['provider'] == baseline_provider]['price_per_hr'].dropna()
        if len(baseline_data) == 0:
            raise ValueError(f"No data found for baseline provider: {baseline_provider}")
        
        baseline_mean = np.mean(baseline_data)
        results = {}
        
        for provider in df['provider'].unique():
            if provider == baseline_provider:
                continue
                
            provider_data = df[df['provider'] == provider]['price_per_hr'].dropna()
            if len(provider_data) == 0:
                continue
            
            provider_mean = np.mean(provider_data)
            savings = baseline_mean - provider_mean
            savings_pct = (savings / baseline_mean) * 100
            
            # Statistical test
            comparison = self.compare_providers(df, 'price_per_hr', baseline_provider, provider)
            
            results[provider] = {
                'baseline_cost': baseline_mean,
                'provider_cost': provider_mean,
                'absolute_savings': savings,
                'percent_savings': savings_pct,
                'significant': comparison.significant,
                'p_value': comparison.p_value,
                'ci_95_savings': [comparison.ci_lower * -1, comparison.ci_upper * -1]  # Flip sign for savings
            }
        
        return results
    
    def bootstrap_confidence_interval(self, data: np.ndarray, statistic=np.mean, 
                                     n_bootstrap: int = 10000, confidence: float = 0.95) -> Tuple[float, float]:
        """Calculate bootstrap confidence interval for any statistic"""
        bootstrap_stats = []
        
        for _ in range(n_bootstrap):
            bootstrap_sample = np.random.choice(data, size=len(data), replace=True)
            bootstrap_stats.append(statistic(bootstrap_sample))
        
        alpha = 1 - confidence
        lower_percentile = (alpha / 2) * 100
        upper_percentile = (1 - alpha / 2) * 100
        
        ci_lower = np.percentile(bootstrap_stats, lower_percentile)
        ci_upper = np.percentile(bootstrap_stats, upper_percentile)
        
        return ci_lower, ci_upper
    
    def bayesian_comparison(self, data_a: np.ndarray, data_b: np.ndarray) -> Dict[str, float]:
        """Bayesian comparison of two groups using Monte Carlo simulation"""
        # Simple Bayesian t-test approximation using normal-inverse-gamma priors
        
        # Prior parameters (weak priors)
        mu_0, kappa_0, alpha_0, beta_0 = 0, 1, 1, 1
        
        n_a, n_b = len(data_a), len(data_b)
        mean_a, mean_b = np.mean(data_a), np.mean(data_b)
        var_a, var_b = np.var(data_a, ddof=1), np.var(data_b, ddof=1)
        
        # Posterior parameters for group A
        kappa_n_a = kappa_0 + n_a
        mu_n_a = (kappa_0 * mu_0 + n_a * mean_a) / kappa_n_a
        alpha_n_a = alpha_0 + n_a / 2
        beta_n_a = beta_0 + 0.5 * np.sum((data_a - mean_a)**2) + (kappa_0 * n_a * (mean_a - mu_0)**2) / (2 * kappa_n_a)
        
        # Posterior parameters for group B
        kappa_n_b = kappa_0 + n_b
        mu_n_b = (kappa_0 * mu_0 + n_b * mean_b) / kappa_n_b
        alpha_n_b = alpha_0 + n_b / 2
        beta_n_b = beta_0 + 0.5 * np.sum((data_b - mean_b)**2) + (kappa_0 * n_b * (mean_b - mu_0)**2) / (2 * kappa_n_b)
        
        # Monte Carlo sampling
        n_samples = 10000
        samples_a = []
        samples_b = []
        
        for _ in range(n_samples):
            # Sample precision (inverse variance) from Gamma distribution
            tau_a = np.random.gamma(alpha_n_a, 1/beta_n_a)
            tau_b = np.random.gamma(alpha_n_b, 1/beta_n_b)
            
            # Sample mean from Normal distribution
            sigma_a = 1 / np.sqrt(kappa_n_a * tau_a)
            sigma_b = 1 / np.sqrt(kappa_n_b * tau_b)
            
            mu_sample_a = np.random.normal(mu_n_a, sigma_a)
            mu_sample_b = np.random.normal(mu_n_b, sigma_b)
            
            samples_a.append(mu_sample_a)
            samples_b.append(mu_sample_b)
        
        samples_a = np.array(samples_a)
        samples_b = np.array(samples_b)
        
        # Calculate probability that B > A (B is better if cost is lower)
        prob_b_better = np.mean(samples_b < samples_a)
        
        # Calculate credible intervals for the difference
        diff_samples = samples_b - samples_a
        diff_ci = np.percentile(diff_samples, [2.5, 97.5])
        
        return {
            'prob_b_better_than_a': prob_b_better,
            'mean_diff_posterior': np.mean(diff_samples),
            'diff_ci_95': diff_ci.tolist(),
            'bayes_factor_approx': prob_b_better / (1 - prob_b_better) if prob_b_better != 1 else float('inf')
        }
    
    def multiple_comparisons_correction(self, p_values: List[float], method: str = 'bonferroni') -> List[float]:
        """Apply multiple comparisons correction"""
        p_values = np.array(p_values)
        
        if method == 'bonferroni':
            return (p_values * len(p_values)).clip(0, 1)
        elif method == 'holm':
            # Holm-Bonferroni method
            sorted_indices = np.argsort(p_values)
            corrected_p = np.zeros_like(p_values)
            
            for i, idx in enumerate(sorted_indices):
                corrected_p[idx] = min(1.0, p_values[idx] * (len(p_values) - i))
                
            return corrected_p
        elif method == 'fdr':
            # Benjamini-Hochberg FDR control
            sorted_indices = np.argsort(p_values)
            corrected_p = np.zeros_like(p_values)
            
            for i, idx in enumerate(reversed(sorted_indices)):
                rank = len(p_values) - i
                corrected_p[idx] = min(1.0, p_values[idx] * len(p_values) / rank)
                
            return corrected_p
        else:
            raise ValueError(f"Unknown correction method: {method}")
    
    def power_analysis(self, data_a: np.ndarray, data_b: np.ndarray, alpha: float = 0.05) -> Dict[str, float]:
        """Calculate statistical power and required sample sizes"""
        
        # Effect size (Cohen's d)
        pooled_std = np.sqrt(((len(data_a) - 1) * np.var(data_a, ddof=1) + 
                             (len(data_b) - 1) * np.var(data_b, ddof=1)) / 
                            (len(data_a) + len(data_b) - 2))
        effect_size = abs(np.mean(data_b) - np.mean(data_a)) / pooled_std if pooled_std > 0 else 0
        
        # Current power calculation (approximate)
        n_harmonic = 2 * len(data_a) * len(data_b) / (len(data_a) + len(data_b))
        delta = effect_size * np.sqrt(n_harmonic / 2)
        
        # Power is probability that we reject H0 when H1 is true
        critical_t = stats.t.ppf(1 - alpha/2, len(data_a) + len(data_b) - 2)
        power = 1 - stats.t.cdf(critical_t - delta, len(data_a) + len(data_b) - 2) + \
                stats.t.cdf(-critical_t - delta, len(data_a) + len(data_b) - 2)
        
        # Required sample size for 80% power (approximate)
        if effect_size > 0:
            required_n_per_group = max(2, int(2 * ((stats.norm.ppf(1-alpha/2) + stats.norm.ppf(0.8)) / effect_size)**2))
        else:
            required_n_per_group = float('inf')
        
        return {
            'effect_size_cohens_d': effect_size,
            'current_power': power,
            'required_n_per_group_80_power': required_n_per_group,
            'current_n_a': len(data_a),
            'current_n_b': len(data_b)
        }
    
    def comprehensive_comparison_analysis(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Comprehensive statistical comparison with advanced methods"""
        
        providers = df['provider'].unique()
        metrics = ['price_per_hr', 'cost_per_gpu_hr_effective', 'start_latency_s', 'uptime_pct']
        
        results = {
            'classical_tests': {},
            'bootstrap_results': {},
            'bayesian_results': {},
            'power_analysis': {},
            'multiple_comparisons': {}
        }
        
        # Classical t-tests
        p_values_all = []
        comparison_names = []
        
        for i, provider_a in enumerate(providers):
            for provider_b in providers[i+1:]:
                for metric in metrics:
                    data_a = df[df['provider'] == provider_a][metric].dropna()
                    data_b = df[df['provider'] == provider_b][metric].dropna()
                    
                    if len(data_a) < 3 or len(data_b) < 3:
                        continue
                    
                    comparison_key = f"{provider_a}_vs_{provider_b}_{metric}"
                    comparison_names.append(comparison_key)
                    
                    # Classical t-test
                    try:
                        classical_result = self.compare_providers(df, metric, provider_a, provider_b)
                        results['classical_tests'][comparison_key] = {
                            'mean_a': classical_result.mean_a,
                            'mean_b': classical_result.mean_b,
                            'p_value': classical_result.p_value,
                            'effect_size': classical_result.effect_size,
                            'significant': classical_result.significant
                        }
                        p_values_all.append(classical_result.p_value)
                        
                        # Bootstrap confidence intervals
                        ci_a = self.bootstrap_confidence_interval(data_a.values)
                        ci_b = self.bootstrap_confidence_interval(data_b.values)
                        results['bootstrap_results'][comparison_key] = {
                            'ci_95_a': ci_a,
                            'ci_95_b': ci_b
                        }
                        
                        # Bayesian comparison
                        bayesian_result = self.bayesian_comparison(data_a.values, data_b.values)
                        results['bayesian_results'][comparison_key] = bayesian_result
                        
                        # Power analysis
                        power_result = self.power_analysis(data_a.values, data_b.values)
                        results['power_analysis'][comparison_key] = power_result
                        
                    except Exception as e:
                        print(f"Warning: Analysis failed for {comparison_key}: {e}")
                        continue
        
        # Multiple comparisons correction
        if p_values_all:
            corrected_bonferroni = self.multiple_comparisons_correction(p_values_all, 'bonferroni')
            corrected_holm = self.multiple_comparisons_correction(p_values_all, 'holm')
            corrected_fdr = self.multiple_comparisons_correction(p_values_all, 'fdr')
            
            results['multiple_comparisons'] = {
                'original_p_values': p_values_all,
                'comparison_names': comparison_names,
                'bonferroni_corrected': corrected_bonferroni.tolist(),
                'holm_corrected': corrected_holm.tolist(),
                'fdr_corrected': corrected_fdr.tolist(),
                'significant_after_bonferroni': sum(corrected_bonferroni < self.alpha),
                'significant_after_holm': sum(corrected_holm < self.alpha),
                'significant_after_fdr': sum(corrected_fdr < self.alpha)
            }
        
        return results

def main():
    parser = argparse.ArgumentParser(description="Statistical analysis of compute provider evaluations")
    parser.add_argument("--input", required=True, help="Input JSONL file with evaluation results")
    parser.add_argument("--output", help="Output JSON file for analysis results")
    parser.add_argument("--baseline", default="aws_on_demand", help="Baseline provider for comparisons")
    parser.add_argument("--confidence", type=float, default=0.95, help="Confidence level for intervals")
    
    args = parser.parse_args()
    
    analyzer = StatisticalAnalyzer()
    
    # Load data
    print(f"Loading data from {args.input}...")
    df = analyzer.load_results(Path(args.input))
    print(f"Loaded {len(df)} experimental results")
    print(f"Providers: {df['provider'].unique().tolist()}")
    
    # Generate analyses
    print("\n=== PROVIDER SUMMARY STATISTICS ===")
    summary_stats = analyzer.provider_summary_stats(df)
    print(summary_stats.to_string(index=False))
    
    print(f"\n=== COST SAVINGS ANALYSIS (vs {args.baseline}) ===")
    cost_analysis = analyzer.cost_savings_analysis(df, args.baseline)
    for provider, stats in cost_analysis.items():
        significance = "***" if stats['significant'] and stats['p_value'] < 0.001 else \
                      "**" if stats['significant'] and stats['p_value'] < 0.01 else \
                      "*" if stats['significant'] else ""
        print(f"{provider:20s}: {stats['percent_savings']:+6.1f}% savings {significance} (p={stats['p_value']:.4f})")
    
    print(f"\n=== BASELINE COMPARISONS ===")
    baseline_results = analyzer.baseline_analysis(df)
    
    # Show key comparisons
    constitutional_vs_aws = baseline_results.get('constitutional_vs_aws_on_demand', {})
    if 'price_per_hr' in constitutional_vs_aws:
        price_result = constitutional_vs_aws['price_per_hr']
        print(f"Constitutional AI vs AWS On-Demand (Cost):")
        print(f"  Savings: ${price_result['improvement']:+.2f}/hr ({price_result['improvement_pct']:+.1f}%)")
        print(f"  95% CI: [${price_result['ci_95'][0]:.2f}, ${price_result['ci_95'][1]:.2f}]")
        print(f"  p-value: {price_result['p_value']:.4f} {'***' if price_result['significant'] else ''}")
    
    # Save results
    if args.output:
        output_data = {
            'summary_statistics': summary_stats.to_dict('records'),
            'cost_savings_analysis': cost_analysis,
            'baseline_comparisons': baseline_results,
            'metadata': {
                'input_file': args.input,
                'n_samples': len(df),
                'providers': df['provider'].unique().tolist(),
                'confidence_level': args.confidence,
                'baseline_provider': args.baseline
            }
        }
        
        with open(args.output, 'w') as f:
            json.dump(output_data, f, indent=2)
        print(f"\nResults saved to {args.output}")

if __name__ == "__main__":
    main()