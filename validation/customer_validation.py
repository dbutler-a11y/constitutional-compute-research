#!/usr/bin/env python3
"""
Customer Validation and Feedback Collection System
Comprehensive framework for validating Constitutional Compute Framework with potential customers
"""

import sys
import json
import sqlite3
import uuid
from pathlib import Path
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

sys.path.append(str(Path(__file__).parent.parent))

@dataclass
class CustomerProfile:
    id: str
    name: str
    company: str
    role: str
    email: str
    company_size: str  # "startup", "small", "medium", "enterprise"
    current_compute_spend: Optional[float]
    primary_use_case: str  # "training", "inference", "research", "batch"
    pain_points: List[str]
    created_at: str
    
@dataclass
class FeedbackResponse:
    id: str
    customer_id: str
    timestamp: str
    category: str  # "value_prop", "pricing", "features", "usability", "competitive"
    rating: int  # 1-5 scale
    comment: str
    specific_feature: Optional[str]
    would_recommend: bool
    likelihood_to_purchase: int  # 1-10 scale
    
@dataclass
class ValidationTest:
    id: str
    name: str
    description: str
    target_audience: str
    hypothesis: str
    success_metrics: Dict[str, float]
    status: str  # "planned", "active", "completed", "paused"
    created_at: str
    completed_at: Optional[str]
    
@dataclass
class ValidationResult:
    test_id: str
    customer_id: str
    outcome: str  # "validated", "rejected", "neutral"
    metrics_achieved: Dict[str, float]
    insights: List[str]
    next_actions: List[str]

class CustomerValidationSystem:
    """Comprehensive customer validation and feedback collection system"""
    
    def __init__(self, db_path: str = "customer_validation.db"):
        self.db_path = db_path
        self.init_database()
        
    def init_database(self):
        """Initialize SQLite database for customer data"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Customer profiles table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customer_profiles (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                company_size TEXT NOT NULL,
                current_compute_spend REAL,
                primary_use_case TEXT NOT NULL,
                pain_points TEXT NOT NULL,  -- JSON array
                created_at TEXT NOT NULL
            )
        """)
        
        # Feedback responses table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS feedback_responses (
                id TEXT PRIMARY KEY,
                customer_id TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                category TEXT NOT NULL,
                rating INTEGER NOT NULL,
                comment TEXT NOT NULL,
                specific_feature TEXT,
                would_recommend INTEGER NOT NULL,  -- 0 or 1
                likelihood_to_purchase INTEGER NOT NULL,
                FOREIGN KEY (customer_id) REFERENCES customer_profiles (id)
            )
        """)
        
        # Validation tests table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS validation_tests (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                description TEXT NOT NULL,
                target_audience TEXT NOT NULL,
                hypothesis TEXT NOT NULL,
                success_metrics TEXT NOT NULL,  -- JSON
                status TEXT NOT NULL,
                created_at TEXT NOT NULL,
                completed_at TEXT
            )
        """)
        
        # Validation results table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS validation_results (
                id TEXT PRIMARY KEY,
                test_id TEXT NOT NULL,
                customer_id TEXT NOT NULL,
                outcome TEXT NOT NULL,
                metrics_achieved TEXT NOT NULL,  -- JSON
                insights TEXT NOT NULL,  -- JSON array
                next_actions TEXT NOT NULL,  -- JSON array
                created_at TEXT NOT NULL,
                FOREIGN KEY (test_id) REFERENCES validation_tests (id),
                FOREIGN KEY (customer_id) REFERENCES customer_profiles (id)
            )
        """)
        
        conn.commit()
        conn.close()
    
    def add_customer_profile(self, profile: CustomerProfile) -> str:
        """Add a new customer profile"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO customer_profiles 
            (id, name, company, role, email, company_size, current_compute_spend, 
             primary_use_case, pain_points, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            profile.id, profile.name, profile.company, profile.role, profile.email,
            profile.company_size, profile.current_compute_spend, profile.primary_use_case,
            json.dumps(profile.pain_points), profile.created_at
        ))
        
        conn.commit()
        conn.close()
        return profile.id
    
    def collect_feedback(self, feedback: FeedbackResponse) -> str:
        """Collect feedback from a customer"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO feedback_responses
            (id, customer_id, timestamp, category, rating, comment, 
             specific_feature, would_recommend, likelihood_to_purchase)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            feedback.id, feedback.customer_id, feedback.timestamp, feedback.category,
            feedback.rating, feedback.comment, feedback.specific_feature,
            1 if feedback.would_recommend else 0, feedback.likelihood_to_purchase
        ))
        
        conn.commit()
        conn.close()
        return feedback.id
    
    def create_validation_test(self, test: ValidationTest) -> str:
        """Create a new validation test"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO validation_tests
            (id, name, description, target_audience, hypothesis, success_metrics, status, created_at, completed_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            test.id, test.name, test.description, test.target_audience, test.hypothesis,
            json.dumps(test.success_metrics), test.status, test.created_at, test.completed_at
        ))
        
        conn.commit()
        conn.close()
        return test.id
    
    def record_validation_result(self, result: ValidationResult) -> str:
        """Record validation test result"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        result_id = str(uuid.uuid4())
        
        cursor.execute("""
            INSERT INTO validation_results
            (id, test_id, customer_id, outcome, metrics_achieved, insights, next_actions, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            result_id, result.test_id, result.customer_id, result.outcome,
            json.dumps(result.metrics_achieved), json.dumps(result.insights),
            json.dumps(result.next_actions), datetime.utcnow().isoformat()
        ))
        
        conn.commit()
        conn.close()
        return result_id
    
    def generate_customer_insights_report(self) -> Dict[str, Any]:
        """Generate comprehensive customer insights report"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Customer demographics
        cursor.execute("""
            SELECT company_size, COUNT(*) as count, AVG(current_compute_spend) as avg_spend
            FROM customer_profiles 
            WHERE current_compute_spend IS NOT NULL
            GROUP BY company_size
        """)
        demographics = cursor.fetchall()
        
        # Use case distribution
        cursor.execute("""
            SELECT primary_use_case, COUNT(*) as count
            FROM customer_profiles
            GROUP BY primary_use_case
        """)
        use_cases = cursor.fetchall()
        
        # Feedback analysis
        cursor.execute("""
            SELECT category, AVG(rating) as avg_rating, AVG(likelihood_to_purchase) as avg_purchase_intent,
                   COUNT(*) as response_count
            FROM feedback_responses
            GROUP BY category
        """)
        feedback_analysis = cursor.fetchall()
        
        # Overall satisfaction
        cursor.execute("""
            SELECT AVG(rating) as overall_rating, 
                   AVG(likelihood_to_purchase) as overall_purchase_intent,
                   AVG(CASE WHEN would_recommend = 1 THEN 1.0 ELSE 0.0 END) as nps_score
            FROM feedback_responses
        """)
        overall_metrics = cursor.fetchone()
        
        # Pain points analysis
        cursor.execute("SELECT pain_points FROM customer_profiles")
        pain_points_data = cursor.fetchall()
        
        all_pain_points = []
        for (pain_points_json,) in pain_points_data:
            try:
                pain_points = json.loads(pain_points_json)
                all_pain_points.extend(pain_points)
            except json.JSONDecodeError:
                continue
        
        # Count pain point frequency
        pain_point_counts = {}
        for pain_point in all_pain_points:
            pain_point_counts[pain_point] = pain_point_counts.get(pain_point, 0) + 1
        
        top_pain_points = sorted(pain_point_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        
        conn.close()
        
        return {
            'customer_demographics': {
                'by_company_size': [{'size': size, 'count': count, 'avg_spend': spend} 
                                   for size, count, spend in demographics],
                'by_use_case': [{'use_case': use_case, 'count': count} 
                               for use_case, count in use_cases]
            },
            'feedback_analysis': {
                'by_category': [{'category': cat, 'avg_rating': rating, 
                                'avg_purchase_intent': intent, 'responses': count}
                               for cat, rating, intent, count in feedback_analysis],
                'overall_metrics': {
                    'avg_rating': overall_metrics[0],
                    'avg_purchase_intent': overall_metrics[1],
                    'nps_score': overall_metrics[2]
                }
            },
            'pain_points': {
                'top_pain_points': [{'pain_point': point, 'mentions': count} 
                                   for point, count in top_pain_points]
            }
        }
    
    def setup_validation_framework(self) -> List[ValidationTest]:
        """Set up comprehensive validation test framework"""
        
        validation_tests = [
            ValidationTest(
                id=str(uuid.uuid4()),
                name="Value Proposition Validation",
                description="Test if customers understand and value our constitutional governance + cost savings proposition",
                target_audience="ML Engineers, DevOps, CTOs",
                hypothesis="Customers will value 20-40% cost savings with constitutional governance over pure cost optimization",
                success_metrics={
                    "understanding_score": 4.0,  # out of 5
                    "value_perception": 4.0,     # out of 5
                    "purchase_intent": 7.0       # out of 10
                },
                status="planned",
                created_at=datetime.utcnow().isoformat(),
                completed_at=None
            ),
            ValidationTest(
                id=str(uuid.uuid4()),
                name="Pricing Model Validation",
                description="Test customer acceptance of our arbitrage-based pricing model",
                target_audience="Finance, Procurement, Technical Decision Makers",
                hypothesis="Customers prefer transparent arbitrage model over markup-based pricing",
                success_metrics={
                    "pricing_acceptance": 3.5,   # out of 5
                    "transparency_value": 4.0,   # out of 5
                    "competitive_preference": 0.6  # percentage preferring us
                },
                status="planned",
                created_at=datetime.utcnow().isoformat(),
                completed_at=None
            ),
            ValidationTest(
                id=str(uuid.uuid4()),
                name="Feature Priority Validation",
                description="Identify which features customers value most for MVP",
                target_audience="Current cloud compute users",
                hypothesis="Cost optimization and reliability monitoring are top priorities over advanced features",
                success_metrics={
                    "feature_ranking_accuracy": 0.8,  # correlation with our priorities
                    "mvp_feature_satisfaction": 4.0,  # out of 5
                    "feature_request_alignment": 0.7   # percentage of requests we can fulfill
                },
                status="planned", 
                created_at=datetime.utcnow().isoformat(),
                completed_at=None
            ),
            ValidationTest(
                id=str(uuid.uuid4()),
                name="Competitive Positioning Validation",
                description="Test our positioning against AWS, Azure, GCP and specialized providers",
                target_audience="Decision makers evaluating cloud providers",
                hypothesis="Constitutional governance differentiator resonates better than pure cost savings",
                success_metrics={
                    "differentiation_clarity": 4.0,  # out of 5
                    "competitive_advantage": 3.5,    # out of 5
                    "switching_consideration": 0.4    # percentage willing to switch
                },
                status="planned",
                created_at=datetime.utcnow().isoformat(),
                completed_at=None
            ),
            ValidationTest(
                id=str(uuid.uuid4()),
                name="Early Adopter Identification",
                description="Identify characteristics of customers most likely to be early adopters",
                target_audience="AI/ML companies, Research institutions, Startups",
                hypothesis="Startups and research institutions with cost pressure will be early adopters",
                success_metrics={
                    "early_adopter_rate": 0.2,       # percentage interested in pilot
                    "profile_prediction_accuracy": 0.8,  # our targeting accuracy
                    "pilot_conversion_rate": 0.5      # pilot to customer rate
                },
                status="planned",
                created_at=datetime.utcnow().isoformat(),
                completed_at=None
            )
        ]
        
        # Add tests to database
        for test in validation_tests:
            self.create_validation_test(test)
        
        return validation_tests
    
    def create_customer_survey(self, survey_type: str = "comprehensive") -> Dict[str, Any]:
        """Generate customer survey questions"""
        
        if survey_type == "comprehensive":
            return {
                "title": "Constitutional Compute Framework - Customer Validation Survey",
                "description": "Help us build the future of AI compute infrastructure",
                "sections": [
                    {
                        "section": "Background & Current State",
                        "questions": [
                            {
                                "id": "company_info",
                                "type": "multiple_choice",
                                "question": "What best describes your company size?",
                                "options": ["Startup (1-10 people)", "Small (11-50)", "Medium (51-500)", "Enterprise (500+)"],
                                "required": True
                            },
                            {
                                "id": "role",
                                "type": "text",
                                "question": "What is your role in compute infrastructure decisions?",
                                "required": True
                            },
                            {
                                "id": "current_spend",
                                "type": "multiple_choice",
                                "question": "What's your monthly compute spending?",
                                "options": ["<$1K", "$1K-$10K", "$10K-$100K", "$100K-$1M", ">$1M", "Prefer not to say"],
                                "required": False
                            },
                            {
                                "id": "primary_use_case",
                                "type": "multiple_choice",
                                "question": "What's your primary AI/ML compute use case?",
                                "options": ["Training large models", "Inference/serving", "Research/experimentation", "Batch processing", "Other"],
                                "required": True
                            }
                        ]
                    },
                    {
                        "section": "Pain Points & Challenges",
                        "questions": [
                            {
                                "id": "biggest_challenges",
                                "type": "multiple_select",
                                "question": "What are your biggest compute infrastructure challenges? (Select all that apply)",
                                "options": [
                                    "High costs", "Unpredictable pricing", "Resource availability",
                                    "Performance inconsistency", "Vendor lock-in", "Lack of transparency",
                                    "Compliance/governance", "Technical complexity", "Poor support"
                                ],
                                "required": True
                            },
                            {
                                "id": "cost_pain",
                                "type": "rating",
                                "question": "How much of a problem are compute costs for your organization?",
                                "scale": 5,
                                "labels": ["Not a problem", "Major problem"],
                                "required": True
                            }
                        ]
                    },
                    {
                        "section": "Constitutional AI Concept",
                        "questions": [
                            {
                                "id": "constitutional_understanding",
                                "type": "rating",
                                "question": "After reading our explanation, how well do you understand 'Constitutional AI governance'?",
                                "scale": 5,
                                "labels": ["Not at all", "Completely"],
                                "required": True
                            },
                            {
                                "id": "constitutional_value",
                                "type": "rating",
                                "question": "How valuable would constitutional governance be for your organization?",
                                "scale": 5,
                                "labels": ["Not valuable", "Extremely valuable"],
                                "required": True
                            },
                            {
                                "id": "governance_importance",
                                "type": "multiple_choice",
                                "question": "How important is AI governance/ethics in your infrastructure decisions?",
                                "options": ["Critical factor", "Important consideration", "Nice to have", "Not relevant"],
                                "required": True
                            }
                        ]
                    },
                    {
                        "section": "Product Concept Feedback",
                        "questions": [
                            {
                                "id": "value_prop_rating",
                                "type": "rating",
                                "question": "How compelling is our value proposition (20-40% cost savings + constitutional governance)?",
                                "scale": 5,
                                "labels": ["Not compelling", "Very compelling"],
                                "required": True
                            },
                            {
                                "id": "feature_priorities",
                                "type": "ranking",
                                "question": "Rank these features by importance to you:",
                                "options": [
                                    "Cost optimization", "Provider reliability monitoring", "Constitutional compliance scoring",
                                    "Multi-provider orchestration", "Real-time cost tracking", "Workload routing automation",
                                    "Transparent pricing", "24/7 support"
                                ],
                                "required": True
                            },
                            {
                                "id": "missing_features",
                                "type": "text",
                                "question": "What important features are we missing?",
                                "required": False
                            }
                        ]
                    },
                    {
                        "section": "Competitive & Purchasing Intent",
                        "questions": [
                            {
                                "id": "current_providers",
                                "type": "multiple_select",
                                "question": "Which compute providers do you currently use?",
                                "options": ["AWS", "Google Cloud", "Microsoft Azure", "Specialized AI providers", "On-premises", "Other"],
                                "required": True
                            },
                            {
                                "id": "switching_barriers",
                                "type": "multiple_select",
                                "question": "What would prevent you from switching providers?",
                                "options": [
                                    "Technical integration effort", "Risk of disruption", "Contractual obligations",
                                    "Lack of feature parity", "Team training needs", "Compliance requirements", "Other"
                                ],
                                "required": False
                            },
                            {
                                "id": "purchase_likelihood",
                                "type": "rating",
                                "question": "How likely would you be to try our service?",
                                "scale": 10,
                                "labels": ["Extremely unlikely", "Extremely likely"],
                                "required": True
                            },
                            {
                                "id": "pilot_interest",
                                "type": "multiple_choice",
                                "question": "Would you be interested in a free pilot program?",
                                "options": ["Yes, definitely", "Yes, maybe", "No, not now", "No, not interested"],
                                "required": True
                            },
                            {
                                "id": "recommendation",
                                "type": "rating",
                                "question": "How likely would you be to recommend us to others?",
                                "scale": 10,
                                "labels": ["Extremely unlikely", "Extremely likely"],
                                "required": True
                            }
                        ]
                    },
                    {
                        "section": "Additional Feedback",
                        "questions": [
                            {
                                "id": "general_feedback",
                                "type": "text",
                                "question": "Any other thoughts, questions, or feedback?",
                                "required": False
                            },
                            {
                                "id": "contact_follow_up",
                                "type": "multiple_choice", 
                                "question": "Can we contact you for follow-up questions?",
                                "options": ["Yes, email me", "Yes, schedule a call", "No, thank you"],
                                "required": False
                            }
                        ]
                    }
                ]
            }
        
        elif survey_type == "quick_feedback":
            return {
                "title": "Quick Feedback - Constitutional Compute",
                "description": "2-minute feedback on our concept",
                "sections": [
                    {
                        "section": "Quick Assessment",
                        "questions": [
                            {
                                "id": "concept_rating",
                                "type": "rating",
                                "question": "How interesting is our concept to you?",
                                "scale": 5,
                                "required": True
                            },
                            {
                                "id": "biggest_value",
                                "type": "multiple_choice",
                                "question": "What's the biggest value we offer?",
                                "options": ["Cost savings", "Constitutional governance", "Multi-provider choice", "Transparency"],
                                "required": True
                            },
                            {
                                "id": "likelihood_to_try",
                                "type": "rating",
                                "question": "Likelihood to try our service?",
                                "scale": 10,
                                "required": True
                            }
                        ]
                    }
                ]
            }
    
    def analyze_survey_responses(self, responses: List[Dict]) -> Dict[str, Any]:
        """Analyze survey responses and generate insights"""
        
        insights = {
            'response_count': len(responses),
            'completion_rate': 0,  # Would calculate from survey platform
            'key_findings': [],
            'segment_analysis': {},
            'recommendations': []
        }
        
        if not responses:
            return insights
        
        # Analyze key metrics
        purchase_intents = [r.get('purchase_likelihood', 0) for r in responses if 'purchase_likelihood' in r]
        if purchase_intents:
            avg_purchase_intent = sum(purchase_intents) / len(purchase_intents)
            insights['avg_purchase_intent'] = avg_purchase_intent
            
            if avg_purchase_intent >= 7:
                insights['key_findings'].append("High purchase intent detected (7+ average)")
            elif avg_purchase_intent >= 5:
                insights['key_findings'].append("Moderate purchase intent (5-7 average)")
            else:
                insights['key_findings'].append("Low purchase intent (<5 average) - investigate barriers")
        
        # Constitutional AI value perception
        constitutional_values = [r.get('constitutional_value', 0) for r in responses if 'constitutional_value' in r]
        if constitutional_values:
            avg_constitutional_value = sum(constitutional_values) / len(constitutional_values)
            if avg_constitutional_value >= 4:
                insights['key_findings'].append("Strong constitutional AI value recognition")
            elif avg_constitutional_value < 3:
                insights['key_findings'].append("Constitutional AI concept needs better explanation")
        
        # Pain point analysis
        all_pain_points = []
        for response in responses:
            if 'biggest_challenges' in response:
                if isinstance(response['biggest_challenges'], list):
                    all_pain_points.extend(response['biggest_challenges'])
        
        if all_pain_points:
            pain_point_counts = {}
            for pain in all_pain_points:
                pain_point_counts[pain] = pain_point_counts.get(pain, 0) + 1
            
            top_pain_points = sorted(pain_point_counts.items(), key=lambda x: x[1], reverse=True)[:3]
            insights['top_pain_points'] = top_pain_points
        
        # Generate recommendations
        if avg_purchase_intent < 6:
            insights['recommendations'].append("Focus on addressing switching barriers and demonstrating clear ROI")
        
        if 'High costs' in [p[0] for p in top_pain_points[:2]] if 'top_pain_points' in insights else []:
            insights['recommendations'].append("Emphasize cost savings benefits in messaging")
        
        if avg_constitutional_value < 3.5:
            insights['recommendations'].append("Improve constitutional AI value proposition clarity")
        
        return insights

def main():
    """Set up customer validation framework"""
    print("🎯 Constitutional Compute - Customer Validation Framework")
    print("=" * 60)
    
    validation_system = CustomerValidationSystem()
    
    # Set up validation tests
    print("Setting up validation test framework...")
    validation_tests = validation_system.setup_validation_framework()
    
    print(f"✅ Created {len(validation_tests)} validation tests")
    for test in validation_tests:
        print(f"   • {test.name}")
    
    # Generate customer survey
    print("\nGenerating customer survey...")
    comprehensive_survey = validation_system.create_customer_survey("comprehensive")
    quick_survey = validation_system.create_customer_survey("quick_feedback")
    
    # Save surveys to files
    with open('customer_survey_comprehensive.json', 'w') as f:
        json.dump(comprehensive_survey, f, indent=2)
    
    with open('customer_survey_quick.json', 'w') as f:
        json.dump(quick_survey, f, indent=2)
    
    print("✅ Surveys generated and saved:")
    print("   • customer_survey_comprehensive.json")
    print("   • customer_survey_quick.json")
    
    # Add sample customer profiles
    print("\nAdding sample customer profiles...")
    sample_customers = [
        CustomerProfile(
            id=str(uuid.uuid4()),
            name="Sarah Chen",
            company="AI Startup Inc",
            role="CTO", 
            email="sarah@aistartup.com",
            company_size="startup",
            current_compute_spend=5000.0,
            primary_use_case="training",
            pain_points=["High costs", "Resource availability", "Unpredictable pricing"],
            created_at=datetime.utcnow().isoformat()
        ),
        CustomerProfile(
            id=str(uuid.uuid4()),
            name="Dr. Michael Rodriguez",
            company="University Research Lab",
            role="Research Director",
            email="mrodriguez@university.edu",
            company_size="medium",
            current_compute_spend=15000.0,
            primary_use_case="research",
            pain_points=["High costs", "Compliance/governance", "Technical complexity"],
            created_at=datetime.utcnow().isoformat()
        )
    ]
    
    for customer in sample_customers:
        validation_system.add_customer_profile(customer)
    
    print(f"✅ Added {len(sample_customers)} sample customer profiles")
    
    # Generate insights report
    print("\nGenerating customer insights report...")
    insights = validation_system.generate_customer_insights_report()
    
    with open('customer_insights_report.json', 'w') as f:
        json.dump(insights, f, indent=2)
    
    print("✅ Customer insights report saved: customer_insights_report.json")
    
    print("\n" + "=" * 60)
    print("🚀 CUSTOMER VALIDATION FRAMEWORK READY")
    print("=" * 60)
    print("Next steps:")
    print("1. Distribute surveys to target customers")
    print("2. Collect and analyze feedback responses") 
    print("3. Run validation tests with early adopters")
    print("4. Iterate on product based on insights")
    print("5. Track customer conversion metrics")

if __name__ == "__main__":
    main()