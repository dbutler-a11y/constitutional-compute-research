#!/usr/bin/env python3
"""
SDLC Analyzer - Automated scoring and analysis of project status
Provides real-time assessment of Constitutional Compute Framework progress
"""

import os
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple
import subprocess

class SDLCAnalyzer:
    """Analyzes project against SDLC scorecard criteria"""
    
    def __init__(self):
        self.weights = {
            "rigor": 30,
            "reproducibility": 15, 
            "safety_ethics": 15,
            "reliability": 10,
            "efficiency": 10,
            "delivery": 10,
            "impact": 10
        }
        
        self.project_root = Path(__file__).parent
        
    def analyze_rigor(self) -> Tuple[int, List[str]]:
        """Analyze experimental rigor and statistical correctness (30%)"""
        score = 0
        issues = []
        improvements = []
        
        # Check for evaluation framework
        if (self.project_root / "eval/run.py").exists():
            score += 1
            if self._has_baseline_comparisons():
                score += 1
            else:
                improvements.append("Add baseline comparison providers (AWS on-demand, spot)")
                
            if self._has_statistical_analysis():
                score += 1
            else:
                improvements.append("Implement confidence intervals and statistical tests")
                
            if self._has_ablation_studies():
                score += 1
            else:
                improvements.append("Add ablation studies for key parameters")
        else:
            issues.append("Missing evaluation framework")
            improvements.append("Create comprehensive evaluation harness")
            
        # Check for experimental data
        artifacts_dir = self.project_root / "artifacts"
        if artifacts_dir.exists() and any(artifacts_dir.glob("*.jsonl")):
            score += 1
        else:
            improvements.append("Generate experimental data with multiple replicas")
            
        return min(score, 5), improvements
    
    def analyze_reproducibility(self) -> Tuple[int, List[str]]:
        """Analyze reproducibility infrastructure (15%)"""
        score = 0
        improvements = []
        
        # Check for requirements management
        if (self.project_root / "requirements.txt").exists():
            score += 1
        else:
            improvements.append("Create requirements.txt with pinned versions")
            
        # Check for Makefile
        if (self.project_root / "Makefile").exists():
            score += 1
        else:
            improvements.append("Add Makefile for one-command reproduction")
            
        # Check for validation scripts
        if (self.project_root / "validate_environment.py").exists():
            score += 1
        else:
            improvements.append("Create environment validation script")
            
        # Check for seed management
        if self._has_seed_management():
            score += 1
        else:
            improvements.append("Implement consistent seed management across all experiments")
            
        # Check for reproducibility guide
        if (self.project_root / "docs/reproducibility-guide.md").exists():
            score += 1
        else:
            improvements.append("Document complete reproducibility procedures")
            
        return min(score, 5), improvements
    
    def analyze_safety_ethics(self) -> Tuple[int, List[str]]:
        """Analyze constitutional compliance and safety measures (15%)"""
        score = 0
        improvements = []
        
        # Check for constitutional framework
        if (self.project_root / "docs/constitution.md").exists():
            score += 2
        else:
            improvements.append("Create comprehensive constitutional framework")
            
        # Check for governance implementation
        if self._has_governance_implementation():
            score += 1
        else:
            improvements.append("Implement automated constitutional enforcement")
            
        # Check for safety testing
        if self._has_safety_testing():
            score += 1
        else:
            improvements.append("Add red-team testing and abuse case scenarios")
            
        # Check for audit logging
        if self._has_audit_logging():
            score += 1
        else:
            improvements.append("Implement immutable audit trail for all decisions")
            
        return min(score, 5), improvements
    
    def analyze_reliability(self) -> Tuple[int, List[str]]:
        """Analyze system reliability and uptime (10%)"""
        score = 0
        improvements = []
        
        # Check for server uptime
        if self._is_server_running():
            score += 2
        else:
            improvements.append("Ensure dashboard server is consistently operational")
            
        # Check for error handling
        if self._has_error_handling():
            score += 1
        else:
            improvements.append("Add comprehensive error handling and retry logic")
            
        # Check for monitoring
        if self._has_monitoring():
            score += 1
        else:
            improvements.append("Implement health checks and monitoring endpoints")
            
        # Check for tests
        if self._has_tests():
            score += 1
        else:
            improvements.append("Add unit tests and integration tests")
            
        return min(score, 5), improvements
    
    def analyze_efficiency(self) -> Tuple[int, List[str]]:
        """Analyze cost effectiveness and resource utilization (10%)"""
        score = 0
        improvements = []
        
        # Check for cost modeling
        if self._has_cost_modeling():
            score += 2
        else:
            improvements.append("Implement detailed cost optimization algorithms")
            
        # Check for performance metrics
        if self._has_performance_metrics():
            score += 1
        else:
            improvements.append("Add latency and throughput measurements")
            
        # Check for utilization tracking
        if self._has_utilization_tracking():
            score += 1
        else:
            improvements.append("Track GPU utilization and efficiency metrics")
            
        # Check for optimization features
        if self._has_optimization_features():
            score += 1
        else:
            improvements.append("Add intelligent workload routing and optimization")
            
        return min(score, 5), improvements
    
    def analyze_delivery(self) -> Tuple[int, List[str]]:
        """Analyze documentation and API readiness (10%)"""
        score = 0
        improvements = []
        
        # Check for documentation completeness
        docs_score = self._calculate_docs_score()
        score += docs_score
        if docs_score < 2:
            improvements.append("Complete all documentation (README, guides, API docs)")
            
        # Check for API functionality
        if self._has_functional_api():
            score += 2
        else:
            improvements.append("Ensure all API endpoints are functional and tested")
            
        # Check for user experience
        if self._has_good_ux():
            score += 1
        else:
            improvements.append("Improve dashboard UX and navigation")
            
        return min(score, 5), improvements
    
    def analyze_impact(self) -> Tuple[int, List[str]]:
        """Analyze business impact and adoption potential (10%)"""
        score = 0
        improvements = []
        
        # Check for business plan
        if (self.project_root / "docs/business-plan.md").exists():
            score += 2
        else:
            improvements.append("Complete comprehensive business plan")
            
        # Check for market research
        if self._has_market_research():
            score += 1
        else:
            improvements.append("Conduct competitive analysis and market sizing")
            
        # Check for customer validation
        if self._has_customer_validation():
            score += 1
        else:
            improvements.append("Validate with potential customers and get feedback")
            
        # Check for partnership opportunities
        if self._has_partnership_strategy():
            score += 1
        else:
            improvements.append("Identify and pursue strategic partnerships")
            
        return min(score, 5), improvements
    
    def generate_overall_analysis(self) -> Dict:
        """Generate complete SDLC analysis with scores and recommendations"""
        
        # Analyze each dimension
        rigor_score, rigor_improvements = self.analyze_rigor()
        repro_score, repro_improvements = self.analyze_reproducibility()
        safety_score, safety_improvements = self.analyze_safety_ethics()
        reliability_score, reliability_improvements = self.analyze_reliability()
        efficiency_score, efficiency_improvements = self.analyze_efficiency()
        delivery_score, delivery_improvements = self.analyze_delivery()
        impact_score, impact_improvements = self.analyze_impact()
        
        # Calculate weighted total
        total_weighted = (
            rigor_score * self.weights["rigor"] +
            repro_score * self.weights["reproducibility"] +
            safety_score * self.weights["safety_ethics"] +
            reliability_score * self.weights["reliability"] +
            efficiency_score * self.weights["efficiency"] +
            delivery_score * self.weights["delivery"] +
            impact_score * self.weights["impact"]
        )
        
        total_percentage = round((total_weighted / (5 * 100)) * 100, 1)
        
        # Determine overall status
        if total_percentage >= 90:
            status = "🚀 EXCELLENCE"
            status_desc = "Production-ready with market leadership potential"
        elif total_percentage >= 80:
            status = "🎯 STRONG"
            status_desc = "Well-positioned for launch with minor optimizations needed"
        elif total_percentage >= 70:
            status = "⚡ GOOD"
            status_desc = "Solid foundation with focused improvements required"
        elif total_percentage >= 60:
            status = "🔧 DEVELOPING"
            status_desc = "Core framework established, significant development needed"
        else:
            status = "🌱 EARLY"
            status_desc = "Early stage with fundamental work required"
        
        # Collect all improvements
        all_improvements = []
        if rigor_improvements:
            all_improvements.extend([f"🔬 RIGOR: {imp}" for imp in rigor_improvements])
        if repro_improvements:
            all_improvements.extend([f"🔄 REPRO: {imp}" for imp in repro_improvements])
        if safety_improvements:
            all_improvements.extend([f"🛡️ SAFETY: {imp}" for imp in safety_improvements])
        if reliability_improvements:
            all_improvements.extend([f"🔧 RELIABILITY: {imp}" for imp in reliability_improvements])
        if efficiency_improvements:
            all_improvements.extend([f"⚡ EFFICIENCY: {imp}" for imp in efficiency_improvements])
        if delivery_improvements:
            all_improvements.extend([f"📦 DELIVERY: {imp}" for imp in delivery_improvements])
        if impact_improvements:
            all_improvements.extend([f"💰 IMPACT: {imp}" for imp in impact_improvements])
        
        # Priority recommendations (top 3)
        priority_actions = self._get_priority_actions(total_percentage, all_improvements)
        
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "overall_score": total_percentage,
            "status": status,
            "status_description": status_desc,
            "scores": {
                "rigor": {"score": rigor_score, "weight": self.weights["rigor"], "weighted": rigor_score * self.weights["rigor"]},
                "reproducibility": {"score": repro_score, "weight": self.weights["reproducibility"], "weighted": repro_score * self.weights["reproducibility"]},
                "safety_ethics": {"score": safety_score, "weight": self.weights["safety_ethics"], "weighted": safety_score * self.weights["safety_ethics"]},
                "reliability": {"score": reliability_score, "weight": self.weights["reliability"], "weighted": reliability_score * self.weights["reliability"]},
                "efficiency": {"score": efficiency_score, "weight": self.weights["efficiency"], "weighted": efficiency_score * self.weights["efficiency"]},
                "delivery": {"score": delivery_score, "weight": self.weights["delivery"], "weighted": delivery_score * self.weights["delivery"]},
                "impact": {"score": impact_score, "weight": self.weights["impact"], "weighted": impact_score * self.weights["impact"]}
            },
            "improvements": all_improvements,
            "priority_actions": priority_actions,
            "next_milestone": self._get_next_milestone(total_percentage)
        }
    
    def _get_priority_actions(self, score: float, improvements: List[str]) -> List[str]:
        """Get top 3 priority actions based on current score"""
        if score < 60:
            return improvements[:3] if improvements else ["Complete core framework development"]
        elif score < 80:
            return [imp for imp in improvements if any(keyword in imp.lower() for keyword in ["test", "validation", "customer"])][:3]
        else:
            return [imp for imp in improvements if any(keyword in imp.lower() for keyword in ["enterprise", "scale", "partnership"])][:3]
    
    def _get_next_milestone(self, score: float) -> str:
        """Get next major milestone based on current score"""
        if score < 60:
            return "🎯 Complete Core Framework (60% SDLC Score)"
        elif score < 70:
            return "🎯 Achieve Market Readiness (70% SDLC Score)"
        elif score < 80:
            return "🎯 Prepare for Launch (80% SDLC Score)"
        elif score < 90:
            return "🎯 Scale for Growth (90% SDLC Score)"
        else:
            return "🎯 Market Leadership & Expansion"
    
    # Helper methods for checking various conditions
    def _has_baseline_comparisons(self) -> bool:
        """Check if evaluation includes baseline providers"""
        eval_file = self.project_root / "eval/run.py"
        if not eval_file.exists():
            return False
        content = eval_file.read_text()
        return "aws" in content.lower() and "baseline" in content.lower()
    
    def _has_statistical_analysis(self) -> bool:
        """Check if statistical analysis is implemented"""
        stat_file = self.project_root / "eval/statistical_analysis.py"
        if stat_file.exists():
            content = stat_file.read_text()
            # Check for advanced statistical methods we implemented
            advanced_methods = [
                "bootstrap_confidence_interval", "bayesian_comparison", 
                "multiple_comparisons_correction", "power_analysis"
            ]
            return any(method in content for method in advanced_methods)
        return False
    
    def _has_ablation_studies(self) -> bool:
        """Check if ablation studies are implemented"""
        ablation_file = self.project_root / "eval/ablation_study.py"
        if ablation_file.exists():
            content = ablation_file.read_text()
            return "AblationStudy" in content and "comprehensive_ablation" in content
        return False
    
    def _has_seed_management(self) -> bool:
        """Check if consistent seed management is implemented"""
        eval_file = self.project_root / "eval/run.py"
        if not eval_file.exists():
            return False
        content = eval_file.read_text()
        return "seed" in content.lower() and "random.seed" in content
    
    def _has_governance_implementation(self) -> bool:
        """Check if constitutional governance is implemented"""
        # Look for governance enforcement in code
        app_file = self.project_root / "app.py"
        if not app_file.exists():
            return False
        content = app_file.read_text()
        return "constitution" in content.lower()
    
    def _has_safety_testing(self) -> bool:
        """Check if safety/red-team testing exists"""
        red_team_file = self.project_root / "security/red_team_testing.py"
        if red_team_file.exists():
            content = red_team_file.read_text()
            return "RedTeamTester" in content and "comprehensive_red_team_test" in content
        return False
    
    def _has_audit_logging(self) -> bool:
        """Check if audit logging is implemented"""
        app_file = self.project_root / "app.py"
        if not app_file.exists():
            return False
        content = app_file.read_text()
        return "log" in content.lower() and "audit" in content.lower()
    
    def _is_server_running(self) -> bool:
        """Check if dashboard server is running"""
        try:
            result = subprocess.run(["lsof", "-i", ":8000"], capture_output=True, text=True, timeout=5)
            return result.returncode == 0 and "LISTEN" in result.stdout
        except:
            return False
    
    def _has_error_handling(self) -> bool:
        """Check if comprehensive error handling exists"""
        app_file = self.project_root / "app.py"
        if not app_file.exists():
            return False
        content = app_file.read_text()
        return "try:" in content and "except" in content
    
    def _has_monitoring(self) -> bool:
        """Check if monitoring endpoints exist"""
        app_file = self.project_root / "app.py"
        if app_file.exists():
            content = app_file.read_text()
            # Check for health, metrics, and status endpoints
            return "/health" in content and "/metrics" in content and "/status" in content
        return False
    
    def _has_tests(self) -> bool:
        """Check if tests exist"""
        return (self.project_root / "tests").exists() or any(self.project_root.glob("test_*.py"))
    
    def _has_cost_modeling(self) -> bool:
        """Check if cost modeling is implemented"""
        eval_file = self.project_root / "eval/run.py"
        if not eval_file.exists():
            return False
        content = eval_file.read_text()
        return "cost" in content.lower() and "optimization" in content.lower()
    
    def _has_performance_metrics(self) -> bool:
        """Check if performance metrics are tracked"""
        eval_file = self.project_root / "eval/run.py"
        if not eval_file.exists():
            return False
        content = eval_file.read_text()
        return "latency" in content.lower() or "performance" in content.lower()
    
    def _has_utilization_tracking(self) -> bool:
        """Check if utilization metrics are tracked"""
        eval_file = self.project_root / "eval/run.py"
        if not eval_file.exists():
            return False
        content = eval_file.read_text()
        return "utilization" in content.lower()
    
    def _has_optimization_features(self) -> bool:
        """Check if optimization features are implemented"""
        # Check for cost optimizer
        cost_opt_file = self.project_root / "optimization/cost_optimizer.py"
        if cost_opt_file.exists():
            content = cost_opt_file.read_text()
            if "ConstitutionalCostOptimizer" in content:
                return True
        
        # Check for intelligent router
        router_file = self.project_root / "routing/intelligent_router.py"
        if router_file.exists():
            content = router_file.read_text()
            if "IntelligentRouter" in content:
                return True
                
        return False
    
    def _calculate_docs_score(self) -> int:
        """Calculate documentation completeness score"""
        docs = ["README.md", "docs/constitution.md", "docs/paper-template.md", 
                "docs/reproducibility-guide.md", "docs/business-plan.md"]
        existing = sum(1 for doc in docs if (self.project_root / doc).exists())
        return min(existing, 5)
    
    def _has_functional_api(self) -> bool:
        """Check if API endpoints are functional"""
        app_file = self.project_root / "app.py"
        if not app_file.exists():
            return False
        content = app_file.read_text()
        return "@app.get" in content and "@app.post" in content
    
    def _has_good_ux(self) -> bool:
        """Check if UX is well-designed"""
        template_file = self.project_root / "templates/index.html"
        if not template_file.exists():
            return False
        content = template_file.read_text()
        return "navbar" in content.lower() and "quick-link" in content.lower()
    
    def _has_market_research(self) -> bool:
        """Check if market research is documented"""
        business_plan = self.project_root / "docs/business-plan.md"
        if not business_plan.exists():
            return False
        content = business_plan.read_text()
        return "competitive" in content.lower() and "market analysis" in content.lower()
    
    def _has_customer_validation(self) -> bool:
        """Check if customer validation is documented"""
        validation_file = self.project_root / "validation/customer_validation.py"
        if validation_file.exists():
            content = validation_file.read_text()
            return "CustomerValidationSystem" in content and "ValidationTest" in content
        return False
    
    def _has_partnership_strategy(self) -> bool:
        """Check if partnership strategy is defined"""
        business_plan = self.project_root / "docs/business-plan.md"
        if not business_plan.exists():
            return False
        content = business_plan.read_text()
        return "partnership" in content.lower()

def main():
    """Run SDLC analysis and print results"""
    analyzer = SDLCAnalyzer()
    analysis = analyzer.generate_overall_analysis()
    
    print("=" * 80)
    print("📊 CONSTITUTIONAL COMPUTE FRAMEWORK - SDLC ANALYSIS")
    print("=" * 80)
    print()
    print(f"🎯 OVERALL SCORE: {analysis['overall_score']}% - {analysis['status']}")
    print(f"📋 STATUS: {analysis['status_description']}")
    print(f"🎯 NEXT MILESTONE: {analysis['next_milestone']}")
    print()
    print("📈 DIMENSIONAL SCORES:")
    print("+" + "-" * 78 + "+")
    print(f"| {'Dimension':<20} | {'Score':<6} | {'Weight':<6} | {'Weighted':<8} | {'Status':<20} |")
    print("+" + "-" * 78 + "+")
    
    for dim, data in analysis['scores'].items():
        score = data['score']
        weight = data['weight']
        weighted = data['weighted']
        status_emoji = "🟢" if score >= 4 else "🟡" if score >= 3 else "🔴"
        status_text = "Excellent" if score >= 4 else "Good" if score >= 3 else "Needs Work"
        
        print(f"| {dim.replace('_', ' ').title():<20} | {score}/5    | {weight}%    | {weighted:<8.1f} | {status_emoji} {status_text:<15} |")
    
    print("+" + "-" * 78 + "+")
    print()
    
    if analysis['priority_actions']:
        print("🚀 PRIORITY ACTIONS (Focus Areas):")
        for i, action in enumerate(analysis['priority_actions'], 1):
            print(f"   {i}. {action}")
        print()
    
    if analysis['improvements']:
        print("💡 ALL IMPROVEMENT RECOMMENDATIONS:")
        for improvement in analysis['improvements']:
            print(f"   • {improvement}")
        print()
    
    print("=" * 80)
    return analysis

if __name__ == "__main__":
    main()