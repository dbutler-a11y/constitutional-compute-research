#!/usr/bin/env python3
"""
API integration tests for FastAPI application
"""

import pytest
import json
import sys
from pathlib import Path
from fastapi.testclient import TestClient

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))

from app import app

client = TestClient(app)

class TestHealthEndpoints:
    """Test health and monitoring endpoints"""
    
    def test_homepage_loads(self):
        """Test that homepage loads successfully"""
        response = client.get("/")
        assert response.status_code == 200
        assert "Constitutional Compute Framework" in response.text
    
    def test_api_experiments_endpoint(self):
        """Test that experiments API endpoint works"""
        response = client.get("/api/experiments")
        assert response.status_code == 200
        
        data = response.json()
        assert "items" in data
        assert isinstance(data["items"], list)
    
    def test_api_summary_endpoint(self):
        """Test that summary API endpoint works"""
        response = client.get("/api/summary")
        assert response.status_code == 200
        
        data = response.json()
        assert "series" in data
        assert isinstance(data["series"], list)


class TestDocumentationPages:
    """Test that all documentation pages load correctly"""
    
    def test_constitution_page(self):
        response = client.get("/constitution")
        assert response.status_code == 200
        assert "Constitutional AI" in response.text or "Constitution" in response.text
    
    def test_business_plan_page(self):
        response = client.get("/business-plan")
        assert response.status_code == 200
        assert "ConstitutionalAI" in response.text or "Business Plan" in response.text
    
    def test_paper_page(self):
        response = client.get("/paper")
        assert response.status_code == 200
        assert "Constitutional Compute" in response.text
    
    def test_reproducibility_page(self):
        response = client.get("/reproducibility")
        assert response.status_code == 200
        assert "Reproducibility" in response.text
    
    def test_readme_page(self):
        response = client.get("/readme")
        assert response.status_code == 200
        assert "Constitutional Compute Framework" in response.text
    
    def test_chatbot_page(self):
        response = client.get("/chatbot")
        assert response.status_code == 200
        assert "AI Assistant" in response.text


class TestChatbotAPI:
    """Test chatbot functionality"""
    
    def test_chat_endpoint_basic(self):
        """Test basic chat functionality"""
        response = client.post("/api/chat", json={
            "message": "Hello",
            "history": []
        })
        
        assert response.status_code == 200
        data = response.json()
        assert "response" in data
        assert "status" in data
        assert data["status"] == "success"
        assert len(data["response"]) > 0
    
    def test_chat_constitutional_ai_question(self):
        """Test chatbot knowledge about Constitutional AI"""
        response = client.post("/api/chat", json={
            "message": "What is Constitutional AI?",
            "history": []
        })
        
        assert response.status_code == 200
        data = response.json()
        assert "Constitutional AI" in data["response"]
        assert "principles" in data["response"].lower()
    
    def test_chat_business_question(self):
        """Test chatbot knowledge about business model"""
        response = client.post("/api/chat", json={
            "message": "What's our revenue model?",
            "history": []
        })
        
        assert response.status_code == 200
        data = response.json()
        assert "revenue" in data["response"].lower()
        assert ("arbitrage" in data["response"].lower() or 
                "subscription" in data["response"].lower())
    
    def test_chat_technical_question(self):
        """Test chatbot knowledge about technical details"""
        response = client.post("/api/chat", json={
            "message": "How do I reproduce the experiments?",
            "history": []
        })
        
        assert response.status_code == 200
        data = response.json()
        assert ("reproduce" in data["response"].lower() or 
                "makefile" in data["response"].lower())
    
    def test_chat_malformed_request(self):
        """Test error handling for malformed requests"""
        response = client.post("/api/chat", json={
            "invalid": "request"
        })
        
        # Should return 422 for validation error
        assert response.status_code == 422
    
    def test_chat_empty_message(self):
        """Test handling of empty messages"""
        response = client.post("/api/chat", json={
            "message": "",
            "history": []
        })
        
        assert response.status_code == 200
        data = response.json()
        # Should still provide a response suggesting topics
        assert len(data["response"]) > 0


class TestExperimentLogging:
    """Test experiment logging functionality"""
    
    def test_log_experiment_success(self):
        """Test successful experiment logging"""
        experiment_data = {
            "project": "test-project",
            "phase": "Test",
            "scores": {
                "rigor": 4,
                "repro": 3,
                "safety": 4,
                "reliability": 3,
                "efficiency": 3,
                "delivery": 4,
                "impact": 3
            },
            "notes": "Test experiment for API testing"
        }
        
        response = client.post("/api/experiment", json=experiment_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["ok"] == True
        assert "total" in data
        assert isinstance(data["total"], (int, float))
    
    def test_log_experiment_validation(self):
        """Test experiment validation"""
        # Missing required fields
        invalid_data = {
            "project": "test",
            "phase": "Test"
            # Missing scores
        }
        
        response = client.post("/api/experiment", json=invalid_data)
        assert response.status_code == 422  # Validation error
    
    def test_sdlc_score_calculation(self):
        """Test SDLC score calculation"""
        experiment_data = {
            "project": "score-test",
            "phase": "Test", 
            "scores": {
                "rigor": 5,
                "repro": 5,
                "safety": 5,
                "reliability": 5,
                "efficiency": 5,
                "delivery": 5,
                "impact": 5
            }
        }
        
        response = client.post("/api/experiment", json=experiment_data)
        assert response.status_code == 200
        
        data = response.json()
        # Perfect scores should give 100%
        assert data["total"] == 100.0


class TestErrorHandling:
    """Test error handling and edge cases"""
    
    def test_nonexistent_page_404(self):
        """Test that nonexistent pages return 404"""
        response = client.get("/nonexistent-page")
        assert response.status_code == 404
    
    def test_api_docs_redirect(self):
        """Test API docs redirect"""
        response = client.get("/api/docs")
        assert response.status_code == 200
        assert "refresh" in response.text.lower()


class TestSecurity:
    """Basic security tests"""
    
    def test_no_sql_injection_in_experiments(self):
        """Test that API handles SQL injection attempts safely"""
        malicious_data = {
            "project": "'; DROP TABLE experiments; --",
            "phase": "Test",
            "scores": {
                "rigor": 1,
                "repro": 1,
                "safety": 1,
                "reliability": 1,
                "efficiency": 1,
                "delivery": 1,
                "impact": 1
            }
        }
        
        # Should not crash the application
        response = client.post("/api/experiment", json=malicious_data)
        assert response.status_code in [200, 422]  # Either success or validation error
    
    def test_no_script_injection_in_chat(self):
        """Test that chat API handles script injection safely"""
        response = client.post("/api/chat", json={
            "message": "<script>alert('xss')</script>",
            "history": []
        })
        
        assert response.status_code == 200
        data = response.json()
        # Response should not contain executable script
        assert "<script>" not in data["response"]


class TestPerformance:
    """Basic performance tests"""
    
    def test_homepage_response_time(self):
        """Test that homepage loads quickly"""
        import time
        start = time.time()
        response = client.get("/")
        end = time.time()
        
        assert response.status_code == 200
        assert (end - start) < 2.0  # Should load in under 2 seconds
    
    def test_api_response_time(self):
        """Test that API endpoints respond quickly"""
        import time
        start = time.time()
        response = client.get("/api/experiments")
        end = time.time()
        
        assert response.status_code == 200
        assert (end - start) < 1.0  # Should respond in under 1 second
    
    def test_chat_response_time(self):
        """Test that chat responses are timely"""
        import time
        start = time.time()
        response = client.post("/api/chat", json={
            "message": "Hello",
            "history": []
        })
        end = time.time()
        
        assert response.status_code == 200
        assert (end - start) < 3.0  # Chat should respond in under 3 seconds


if __name__ == "__main__":
    pytest.main([__file__, "-v"])