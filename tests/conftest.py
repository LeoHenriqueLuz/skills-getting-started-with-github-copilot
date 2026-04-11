"""
Pytest configuration and fixtures for FastAPI app tests.

Provides:
- app: FastAPI TestClient instance
- sample_activities: Fresh test data for activities
"""

import pytest
from fastapi.testclient import TestClient
from src.app import app


@pytest.fixture
def client():
    """
    Arrange: Provides a FastAPI TestClient connected to the app.
    
    Ensures each test gets a fresh client instance.
    """
    return TestClient(app)


@pytest.fixture
def sample_activities():
    """
    Arrange: Provides clean test data with sample activities.
    
    Returns a dictionary of activities for testing GET /activities
    and as reference data for POST /signup tests.
    """
    return {
        "Chess Club": {
            "description": "Learn strategies and compete in chess tournaments",
            "schedule": "Fridays, 3:30 PM - 5:00 PM",
            "max_participants": 12,
            "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
        },
        "Programming Class": {
            "description": "Learn programming fundamentals and build software projects",
            "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
            "max_participants": 20,
            "participants": ["emma@mergington.edu"]
        },
        "Gym Class": {
            "description": "Physical education and sports activities",
            "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
            "max_participants": 30,
            "participants": []
        }
    }
