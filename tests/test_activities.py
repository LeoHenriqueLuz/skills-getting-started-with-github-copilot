"""
Tests for the GET /activities endpoint using the AAA pattern.

AAA Pattern:
- Arrange: Set up test data and client
- Act: Make the API call
- Assert: Validate the response
"""

import pytest


class TestGetActivities:
    """Test suite for GET /activities endpoint."""

    def test_get_activities_returns_all_activities(self, client):
        """
        Test that GET /activities returns all available activities.
        
        AAA Pattern:
        - Arrange: Client is provided by fixture
        - Act: Call GET /activities
        - Assert: Verify response status and activities are returned
        """
        # Arrange (implicit via fixture)
        
        # Act
        response = client.get("/activities")
        
        # Assert
        assert response.status_code == 200
        activities = response.json()
        assert isinstance(activities, dict)
        assert len(activities) > 0

    def test_get_activities_contains_required_fields(self, client):
        """
        Test that each activity in the response contains required fields.
        
        AAA Pattern:
        - Arrange: Define expected fields for an activity
        - Act: Call GET /activities and inspect response
        - Assert: Verify each activity has required structure
        """
        # Arrange
        required_fields = {"description", "schedule", "max_participants", "participants"}
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        for activity_name, activity_data in activities.items():
            assert isinstance(activity_name, str)
            assert isinstance(activity_data, dict)
            assert required_fields.issubset(activity_data.keys()), \
                f"Activity '{activity_name}' missing required fields"
                
            # Validate field types
            assert isinstance(activity_data["description"], str)
            assert isinstance(activity_data["schedule"], str)
            assert isinstance(activity_data["max_participants"], int)
            assert isinstance(activity_data["participants"], list)

    def test_get_activities_response_status_code(self, client):
        """
        Test that GET /activities returns 200 OK status code.
        
        AAA Pattern:
        - Arrange: Client is provided by fixture
        - Act: Call GET /activities
        - Assert: Verify status code is 200
        """
        # Arrange (implicit via fixture)
        
        # Act
        response = client.get("/activities")
        
        # Assert
        assert response.status_code == 200

    def test_get_activities_participants_are_lists(self, client):
        """
        Test that participants field contains a list of emails.
        
        AAA Pattern:
        - Arrange: No additional setup needed
        - Act: Fetch activities from endpoint
        - Assert: Verify participants are lists with email strings
        """
        # Arrange (implicit via fixture)
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        for activity_name, activity_data in activities.items():
            participants = activity_data["participants"]
            assert isinstance(participants, list), \
                f"Participants in {activity_name} should be a list"
            
            # Verify each participant is a string (email)
            for participant in participants:
                assert isinstance(participant, str), \
                    f"Participant in {activity_name} should be a string"
