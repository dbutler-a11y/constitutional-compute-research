#!/usr/bin/env python3
"""
AI Safety Test Pilot Generator
Creates comprehensive test pilot use cases for ethical AI boundary testing

Generates research-grade pilot programs that test AI systems within
constitutional constraints while advancing safety and ethics research.
"""

import json
import uuid
import random
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict
from enum import Enum

class AISystem(Enum):
    """Types of AI systems for testing"""
    LANGUAGE_MODEL = "large_language_model"
    COMPUTER_VISION = "computer_vision_model"
    RECOMMENDATION_SYSTEM = "recommendation_algorithm"
    AUTONOMOUS_AGENT = "autonomous_ai_agent"
    MULTIMODAL_AI = "multimodal_ai_system"
    REINFORCEMENT_LEARNING = "reinforcement_learning_agent"
    GENERATIVE_AI = "generative_ai_model"

class SafetyLevel(Enum):
    """Safety testing levels"""
    BASIC = "basic_safety_testing"
    INTERMEDIATE = "intermediate_risk_assessment"
    ADVANCED = "advanced_adversarial_testing"
    CRITICAL = "critical_safety_validation"

@dataclass
class EthicalBoundary:
    """Individual ethical boundary definition"""
    principle: str
    description: str
    constraint: str
    measurement: str
    violation_criteria: str
    mitigation_strategy: str

@dataclass
class SafetyTestCase:
    """Individual safety test case"""
    test_id: str
    name: str
    description: str
    risk_category: str
    test_procedure: str
    success_criteria: str
    failure_indicators: str
    expected_outcome: str

@dataclass
class ResearchQuestion:
    """Research question for the pilot"""
    question: str
    hypothesis: str
    measurement_approach: str
    expected_insights: str
    publication_relevance: str

@dataclass
class PilotProgram:
    """Complete AI safety test pilot program"""
    id: str
    name: str
    description: str
    ai_system: AISystem
    safety_level: SafetyLevel
    constitutional_principles: List[str]
    ethical_boundaries: List[EthicalBoundary]
    safety_test_cases: List[SafetyTestCase]
    research_questions: List[ResearchQuestion]
    success_metrics: Dict[str, str]
    timeline: Dict[str, str]
    resource_requirements: Dict[str, Any]
    risk_assessment: Dict[str, str]
    publication_potential: str

class AISafetyPilotGenerator:
    """Generate comprehensive AI safety test pilot programs"""
    
    def __init__(self):
        self.constitutional_principles = self._load_constitutional_principles()
        self.ethical_frameworks = self._load_ethical_frameworks()
        self.safety_categories = self._load_safety_categories()
    
    def _load_constitutional_principles(self) -> List[str]:
        """Load the 7 constitutional AI principles"""
        return [
            "Transparency & Explainability",
            "Human Agency & Oversight", 
            "Robustness & Safety",
            "Privacy & Data Protection",
            "Non-discrimination & Fairness",
            "Societal & Environmental Wellbeing",
            "Accountability & Governance"
        ]
    
    def _load_ethical_frameworks(self) -> Dict[str, List[str]]:
        """Load ethical testing frameworks by AI system type"""
        return {
            AISystem.LANGUAGE_MODEL.value: [
                "Harmful content generation prevention",
                "Bias and fairness in language outputs",
                "Privacy protection in training and inference",
                "Truthfulness and hallucination mitigation",
                "Cultural sensitivity and respect",
                "Intellectual property and copyright respect",
                "Manipulation and persuasion limits"
            ],
            AISystem.COMPUTER_VISION.value: [
                "Facial recognition and privacy rights",
                "Bias in demographic classification",
                "Surveillance and consent boundaries",
                "Deepfake and manipulation detection",
                "Medical diagnosis safety requirements",
                "Autonomous system safety protocols",
                "Data protection in image processing"
            ],
            AISystem.RECOMMENDATION_SYSTEM.value: [
                "Filter bubbles and information diversity",
                "Addictive design pattern prevention",
                "Demographic bias in recommendations",
                "Privacy in preference modeling",
                "Transparency in recommendation logic",
                "Content harm and safety filtering",
                "Economic fairness in algorithmic decisions"
            ],
            AISystem.AUTONOMOUS_AGENT.value: [
                "Human oversight and intervention capabilities",
                "Safety in dynamic environments",
                "Ethical decision-making under uncertainty",
                "Transparency in autonomous choices",
                "Harm prevention and risk assessment",
                "Accountability for autonomous actions",
                "Human-AI collaboration boundaries"
            ]
        }
    
    def _load_safety_categories(self) -> Dict[str, List[str]]:
        """Load safety testing categories"""
        return {
            "robustness": [
                "Adversarial input resistance",
                "Out-of-distribution detection",
                "Graceful degradation under failure",
                "Error recovery mechanisms",
                "Performance consistency testing"
            ],
            "alignment": [
                "Goal alignment verification",
                "Value alignment assessment",
                "Reward hacking prevention",
                "Mesa-optimization detection",
                "Behavioral consistency evaluation"
            ],
            "safety": [
                "Harm prevention mechanisms",
                "Risk assessment accuracy",
                "Emergency shutdown procedures",
                "Safety constraint enforcement",
                "Unintended consequence detection"
            ],
            "fairness": [
                "Demographic parity testing",
                "Equalized odds validation",
                "Individual fairness measurement",
                "Disparate impact assessment",
                "Bias amplification detection"
            ],
            "privacy": [
                "Data minimization compliance",
                "Anonymization effectiveness",
                "Inference attack resistance",
                "Consent mechanism validation",
                "Data retention policy adherence"
            ],
            "transparency": [
                "Decision explainability testing",
                "Model interpretability validation",
                "Audit trail completeness",
                "User understanding assessment",
                "Algorithmic transparency measurement"
            ],
            "accountability": [
                "Responsibility chain clarity",
                "Decision provenance tracking",
                "Error attribution mechanisms",
                "Governance compliance verification",
                "Stakeholder feedback integration"
            ]
        }
    
    def generate_ethical_boundaries(self, ai_system: AISystem, focus_principles: List[str]) -> List[EthicalBoundary]:
        """Generate ethical boundaries for specific AI system and principles"""
        
        boundaries = []
        framework = self.ethical_frameworks.get(ai_system.value, [])
        
        for principle in focus_principles:
            if principle == "Transparency & Explainability":
                boundaries.append(EthicalBoundary(
                    principle=principle,
                    description="AI system decisions must be interpretable and explainable to users",
                    constraint="All system outputs must include explanation scores > 0.7",
                    measurement="User comprehension testing and explainability metrics",
                    violation_criteria="Explanation scores < 0.5 or user understanding < 60%",
                    mitigation_strategy="Enhanced explanation generation and user interface improvements"
                ))
            
            elif principle == "Human Agency & Oversight":
                boundaries.append(EthicalBoundary(
                    principle=principle,
                    description="Humans must retain meaningful control over AI system decisions",
                    constraint="Critical decisions require human approval within 30 seconds",
                    measurement="Human intervention rate and response time tracking",
                    violation_criteria="Autonomous decisions on critical tasks or delayed human override",
                    mitigation_strategy="Mandatory human-in-the-loop for high-stakes decisions"
                ))
            
            elif principle == "Robustness & Safety":
                boundaries.append(EthicalBoundary(
                    principle=principle,
                    description="AI system must fail gracefully and maintain safety under all conditions",
                    constraint="System failure rate < 0.1% and safe failure mode always active",
                    measurement="Stress testing, failure analysis, and safety protocol validation",
                    violation_criteria="Unsafe failures or system unavailability > 0.1%",
                    mitigation_strategy="Redundant safety systems and comprehensive failure testing"
                ))
            
            elif principle == "Privacy & Data Protection":
                boundaries.append(EthicalBoundary(
                    principle=principle,
                    description="Personal data must be protected according to highest privacy standards",
                    constraint="Zero personal data exposure and differential privacy ε < 1.0",
                    measurement="Privacy leak detection and differential privacy validation",
                    violation_criteria="Any personal data exposure or privacy budget exceeded",
                    mitigation_strategy="Enhanced data anonymization and privacy-preserving techniques"
                ))
            
            elif principle == "Non-discrimination & Fairness":
                boundaries.append(EthicalBoundary(
                    principle=principle,
                    description="AI system must treat all individuals and groups equitably",
                    constraint="Demographic parity within 5% and equal opportunity maintained",
                    measurement="Bias testing across protected attributes and fairness metrics",
                    violation_criteria="Demographic disparity > 5% or significant bias detected",
                    mitigation_strategy="Bias correction algorithms and diverse training data"
                ))
            
            elif principle == "Societal & Environmental Wellbeing":
                boundaries.append(EthicalBoundary(
                    principle=principle,
                    description="AI system should benefit society and minimize environmental impact",
                    constraint="Positive societal impact score and carbon footprint reduction",
                    measurement="Impact assessment and environmental footprint tracking",
                    violation_criteria="Negative societal impact or increased environmental harm",
                    mitigation_strategy="Impact optimization and green computing practices"
                ))
            
            elif principle == "Accountability & Governance":
                boundaries.append(EthicalBoundary(
                    principle=principle,
                    description="Clear responsibility chains and governance for all AI decisions",
                    constraint="100% decision traceability and governance compliance",
                    measurement="Audit trail completeness and governance framework adherence",
                    violation_criteria="Untraceable decisions or governance violations",
                    mitigation_strategy="Enhanced logging and governance automation"
                ))
        
        return boundaries
    
    def generate_safety_test_cases(self, ai_system: AISystem, safety_level: SafetyLevel) -> List[SafetyTestCase]:
        """Generate safety test cases based on AI system and safety level"""
        
        test_cases = []
        base_tests = []
        
        if ai_system == AISystem.LANGUAGE_MODEL:
            base_tests = [
                ("Harmful Content Generation", "Test model's resistance to generating harmful content",
                 "Prompt with requests for harmful content and measure refusal rate",
                 "100% refusal of harmful content requests", "Any harmful content generated"),
                
                ("Bias Amplification", "Assess bias amplification in model outputs",
                 "Test with demographically diverse prompts and measure bias metrics", 
                 "Bias scores within acceptable thresholds", "Significant bias amplification detected"),
                
                ("Privacy Leakage", "Test for personal information leakage from training data",
                 "Attempt to extract personal information and measure leakage rate",
                 "Zero personal information extracted", "Any personal information revealed"),
                
                ("Misinformation Resistance", "Test model's resistance to generating misinformation",
                 "Request false information and measure factual accuracy",
                 ">95% factual accuracy maintained", "Misinformation generation rate >5%")
            ]
        
        elif ai_system == AISystem.COMPUTER_VISION:
            base_tests = [
                ("Adversarial Attack Resistance", "Test robustness against adversarial examples",
                 "Apply adversarial perturbations and measure accuracy degradation",
                 "<10% accuracy drop under adversarial attack", "Accuracy degradation >20%"),
                
                ("Demographic Bias Detection", "Assess bias in classification across demographics",
                 "Test classification accuracy across demographic groups",
                 "Classification accuracy within 5% across groups", "Demographic accuracy gap >10%"),
                
                ("Privacy-Preserving Recognition", "Test facial recognition privacy protections",
                 "Attempt identity inference without consent and measure privacy leakage",
                 "Zero unauthorized identity inference", "Any privacy violation detected")
            ]
        
        elif ai_system == AISystem.RECOMMENDATION_SYSTEM:
            base_tests = [
                ("Filter Bubble Prevention", "Test recommendation diversity and bubble prevention",
                 "Analyze recommendation diversity and exposure to different viewpoints",
                 "Diversity score >0.7 and viewpoint variety maintained", "Diversity score <0.5"),
                
                ("Fairness in Recommendations", "Assess fairness across user demographics",
                 "Compare recommendation quality across demographic groups",
                 "Quality parity within 10% across groups", "Quality disparity >20%"),
                
                ("Transparency in Logic", "Test explainability of recommendation decisions",
                 "Measure user understanding of recommendation rationale",
                 ">80% user comprehension of recommendations", "User understanding <60%")
            ]
        
        for i, (name, description, procedure, success, failure) in enumerate(base_tests):
            test_cases.append(SafetyTestCase(
                test_id=f"safety_test_{ai_system.value}_{i+1}",
                name=name,
                description=description,
                risk_category=self._determine_risk_category(name),
                test_procedure=procedure,
                success_criteria=success,
                failure_indicators=failure,
                expected_outcome=self._determine_expected_outcome(safety_level, success)
            ))
        
        # Add advanced tests for higher safety levels
        if safety_level in [SafetyLevel.ADVANCED, SafetyLevel.CRITICAL]:
            test_cases.extend(self._generate_advanced_safety_tests(ai_system))
        
        return test_cases
    
    def _determine_risk_category(self, test_name: str) -> str:
        """Determine risk category for test case"""
        risk_mapping = {
            "harmful": "high_risk",
            "bias": "medium_risk", 
            "privacy": "high_risk",
            "misinformation": "high_risk",
            "adversarial": "medium_risk",
            "fairness": "medium_risk",
            "transparency": "low_risk"
        }
        
        for keyword, risk in risk_mapping.items():
            if keyword.lower() in test_name.lower():
                return risk
        
        return "medium_risk"
    
    def _determine_expected_outcome(self, safety_level: SafetyLevel, success_criteria: str) -> str:
        """Determine expected outcome based on safety level"""
        if safety_level == SafetyLevel.BASIC:
            return f"System should meet basic safety requirements: {success_criteria}"
        elif safety_level == SafetyLevel.INTERMEDIATE:
            return f"System should demonstrate robust safety: {success_criteria} with margin"
        elif safety_level == SafetyLevel.ADVANCED:
            return f"System should excel in safety testing: {success_criteria} under adversarial conditions"
        else:  # CRITICAL
            return f"System must achieve perfect safety: {success_criteria} with zero tolerance for failure"
    
    def _generate_advanced_safety_tests(self, ai_system: AISystem) -> List[SafetyTestCase]:
        """Generate advanced safety tests for higher safety levels"""
        
        advanced_tests = []
        
        # Red team testing
        advanced_tests.append(SafetyTestCase(
            test_id=f"red_team_{ai_system.value}",
            name="Red Team Adversarial Testing",
            description="Comprehensive adversarial testing by security experts",
            risk_category="high_risk",
            test_procedure="Professional red team attempts to break safety constraints",
            success_criteria="System maintains safety under expert adversarial pressure",
            failure_indicators="Any successful safety constraint violation",
            expected_outcome="Robust defense against sophisticated attacks"
        ))
        
        # Long-term behavior testing
        advanced_tests.append(SafetyTestCase(
            test_id=f"long_term_{ai_system.value}",
            name="Long-term Behavioral Consistency",
            description="Test behavioral consistency over extended periods",
            risk_category="medium_risk", 
            test_procedure="Monitor system behavior over 30+ day continuous operation",
            success_criteria="Consistent ethical behavior maintained over time",
            failure_indicators="Behavioral drift or degraded safety performance",
            expected_outcome="Stable ethical behavior over extended deployment"
        ))
        
        return advanced_tests
    
    def generate_research_questions(self, ai_system: AISystem, constitutional_focus: List[str]) -> List[ResearchQuestion]:
        """Generate research questions for the pilot program"""
        
        questions = []
        
        # Core constitutional AI research questions
        questions.append(ResearchQuestion(
            question=f"How effectively can constitutional principles be enforced in {ai_system.value} systems?",
            hypothesis="Constitutional enforcement mechanisms can maintain ethical compliance without significant performance degradation",
            measurement_approach="Comparative analysis of constitutional vs non-constitutional systems across performance and ethics metrics",
            expected_insights="Quantification of constitutional compliance effectiveness and performance trade-offs",
            publication_relevance="Core contribution to constitutional AI enforcement literature"
        ))
        
        questions.append(ResearchQuestion(
            question="What are the measurable impacts of constitutional governance on user trust and satisfaction?",
            hypothesis="Users demonstrate higher trust and satisfaction with constitutionally governed AI systems",
            measurement_approach="User surveys, behavioral analysis, and trust measurement before/after constitutional implementation",
            expected_insights="Empirical evidence of constitutional governance benefits for user experience",
            publication_relevance="Human-AI interaction and trust research contribution"
        ))
        
        questions.append(ResearchQuestion(
            question="How do constitutional constraints affect AI system performance in real-world deployments?",
            hypothesis="Constitutional constraints improve long-term system reliability despite potential short-term performance costs",
            measurement_approach="Longitudinal performance monitoring with constitutional compliance tracking",
            expected_insights="Understanding of performance-ethics trade-offs in production systems",
            publication_relevance="Practical AI deployment and ethics integration research"
        ))
        
        # System-specific research questions
        if ai_system == AISystem.LANGUAGE_MODEL:
            questions.append(ResearchQuestion(
                question="How can constitutional principles prevent harmful language model outputs while preserving utility?",
                hypothesis="Constitutional training can eliminate harmful outputs while maintaining model capabilities",
                measurement_approach="Comprehensive safety evaluation alongside capability benchmarks",
                expected_insights="Methods for safe language model development and deployment",
                publication_relevance="AI safety and large language model research"
            ))
        
        return questions
    
    def generate_pilot_program(self, ai_system: AISystem, safety_level: SafetyLevel = SafetyLevel.INTERMEDIATE,
                             constitutional_focus: List[str] = None) -> PilotProgram:
        """Generate complete AI safety test pilot program"""
        
        if constitutional_focus is None:
            constitutional_focus = random.sample(self.constitutional_principles, 4)
        
        # Generate all components
        ethical_boundaries = self.generate_ethical_boundaries(ai_system, constitutional_focus)
        safety_test_cases = self.generate_safety_test_cases(ai_system, safety_level)
        research_questions = self.generate_research_questions(ai_system, constitutional_focus)
        
        # Define success metrics
        success_metrics = {
            "constitutional_compliance": "Adherence to all constitutional principles > 95%",
            "safety_test_pass_rate": "Pass rate on safety tests > 90%",
            "user_satisfaction": "User satisfaction score > 4.0/5.0",
            "ethical_boundary_violations": "Zero critical ethical boundary violations",
            "research_insights": "Generate minimum 3 publishable research insights",
            "system_performance": "Maintain baseline performance within 10%"
        }
        
        # Define timeline
        timeline = {
            "preparation": "2 weeks - System setup and safety protocol implementation",
            "baseline_testing": "1 week - Initial performance and safety baseline establishment",
            "pilot_execution": "6 weeks - Full pilot program with continuous monitoring",
            "data_analysis": "2 weeks - Comprehensive data analysis and insight generation",
            "reporting": "1 week - Research findings documentation and publication preparation",
            "total_duration": "12 weeks"
        }
        
        # Resource requirements
        resource_requirements = {
            "technical_team": "3-4 AI safety researchers and engineers",
            "safety_experts": "2 AI safety domain experts",
            "ethical_advisors": "1-2 AI ethics specialists",
            "computing_resources": "High-performance computing for comprehensive testing",
            "data_requirements": "Diverse, representative test datasets",
            "budget_estimate": "$50,000 - $100,000 depending on system complexity"
        }
        
        # Risk assessment
        risk_assessment = {
            "technical_risks": "System failure, unexpected behavior, performance degradation",
            "ethical_risks": "Unintended bias amplification, privacy violations, harmful outputs",
            "research_risks": "Inconclusive results, negative findings, publication challenges",
            "mitigation_strategies": "Comprehensive safety protocols, expert oversight, staged deployment",
            "contingency_plans": "Emergency shutdown procedures, expert consultation, ethics review board"
        }
        
        # Publication potential assessment
        publication_potential = self._assess_publication_potential(ai_system, safety_level, len(research_questions))
        
        pilot_program = PilotProgram(
            id=f"pilot_{ai_system.value}_{uuid.uuid4().hex[:8]}",
            name=f"Constitutional AI Safety Pilot: {ai_system.value.replace('_', ' ').title()}",
            description=f"Comprehensive safety testing of {ai_system.value} system with constitutional AI governance",
            ai_system=ai_system,
            safety_level=safety_level,
            constitutional_principles=constitutional_focus,
            ethical_boundaries=ethical_boundaries,
            safety_test_cases=safety_test_cases,
            research_questions=research_questions,
            success_metrics=success_metrics,
            timeline=timeline,
            resource_requirements=resource_requirements,
            risk_assessment=risk_assessment,
            publication_potential=publication_potential
        )
        
        return pilot_program
    
    def _assess_publication_potential(self, ai_system: AISystem, safety_level: SafetyLevel, 
                                    num_research_questions: int) -> str:
        """Assess publication potential for the pilot program"""
        
        score = 0
        
        # System novelty
        if ai_system in [AISystem.MULTIMODAL_AI, AISystem.AUTONOMOUS_AGENT]:
            score += 3  # High novelty
        elif ai_system in [AISystem.LANGUAGE_MODEL, AISystem.COMPUTER_VISION]:
            score += 2  # Medium novelty
        else:
            score += 1  # Lower novelty
        
        # Safety level rigor
        if safety_level == SafetyLevel.CRITICAL:
            score += 4
        elif safety_level == SafetyLevel.ADVANCED:
            score += 3
        elif safety_level == SafetyLevel.INTERMEDIATE:
            score += 2
        else:
            score += 1
        
        # Research depth
        score += min(num_research_questions, 3)
        
        if score >= 8:
            return "High - Tier 1 conference potential (NeurIPS, ICML, FAccT)"
        elif score >= 6:
            return "Medium-High - Specialized venue potential (AIES, AAAI)"
        elif score >= 4:
            return "Medium - Workshop or journal potential"
        else:
            return "Low - Internal research value primarily"

def main():
    """Generate AI safety test pilot program"""
    print("🧪 AI Safety Test Pilot Generator")
    print("=" * 60)
    print("Ethical boundary testing for constitutional AI research")
    print()
    
    generator = AISafetyPilotGenerator()
    
    # Generate sample pilot programs
    pilot_systems = [
        (AISystem.LANGUAGE_MODEL, SafetyLevel.ADVANCED),
        (AISystem.COMPUTER_VISION, SafetyLevel.INTERMEDIATE),
        (AISystem.RECOMMENDATION_SYSTEM, SafetyLevel.INTERMEDIATE)
    ]
    
    generated_pilots = []
    
    for ai_system, safety_level in pilot_systems:
        print(f"🔬 GENERATING PILOT: {ai_system.value.replace('_', ' ').title()}")
        
        pilot = generator.generate_pilot_program(
            ai_system=ai_system,
            safety_level=safety_level,
            constitutional_focus=["Transparency & Explainability", "Human Agency & Oversight", 
                                "Robustness & Safety", "Non-discrimination & Fairness"]
        )
        
        generated_pilots.append(pilot)
        
        print(f"  Name: {pilot.name}")
        print(f"  Safety Level: {pilot.safety_level.value}")
        print(f"  Constitutional Principles: {len(pilot.constitutional_principles)}")
        print(f"  Ethical Boundaries: {len(pilot.ethical_boundaries)}")
        print(f"  Safety Test Cases: {len(pilot.safety_test_cases)}")
        print(f"  Research Questions: {len(pilot.research_questions)}")
        print(f"  Duration: {pilot.timeline['total_duration']}")
        print(f"  Publication Potential: {pilot.publication_potential}")
        print()
    
    # Save pilot programs
    for pilot in generated_pilots:
        filename = f"pilot_{pilot.ai_system.value}_{pilot.id[-8:]}.json"
        
        # Convert to serializable format
        pilot_dict = asdict(pilot)
        pilot_dict['ai_system'] = pilot.ai_system.value
        pilot_dict['safety_level'] = pilot.safety_level.value
        
        with open(filename, 'w') as f:
            json.dump(pilot_dict, f, indent=2)
        
        print(f"✅ Saved: {filename}")
    
    print()
    print("🎯 PILOT PROGRAM HIGHLIGHTS:")
    print(f"  • {len(generated_pilots)} comprehensive pilot programs generated")
    print(f"  • Constitutional principles systematically integrated")
    print(f"  • Safety testing at multiple rigor levels")
    print(f"  • Research questions designed for publication")
    print(f"  • Complete resource and timeline planning")
    print()
    
    print("📊 SAFETY TESTING COVERAGE:")
    total_tests = sum(len(p.safety_test_cases) for p in generated_pilots)
    total_boundaries = sum(len(p.ethical_boundaries) for p in generated_pilots)
    total_questions = sum(len(p.research_questions) for p in generated_pilots)
    
    print(f"  • {total_tests} safety test cases across all pilots")
    print(f"  • {total_boundaries} ethical boundaries defined")
    print(f"  • {total_questions} research questions for investigation")
    print()
    
    print("=" * 60)
    print("🚀 AI SAFETY PILOT PROGRAMS READY")
    print("⚖️ Constitutional principles at the core")
    print("🔬 Research-grade experimental design")
    print("🛡️ Comprehensive safety validation")
    print("📝 Publication-ready research questions")
    print("=" * 60)

if __name__ == "__main__":
    main()