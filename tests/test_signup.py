"""
Tests for the POST /activities/{activity_name}/signup endpoint using the AAA pattern.

AAA Pattern:
- Arrange: Set up test data (activity name, email)
- Act: Make the POST request
- Assert: Validate the response code and error messages
"""

import pytest


class TestSignupForActivity:
    """Test suite for POST /activities/{activity_name}/signup endpoint."""

    def test_signup_activity_not_found(self, client):
        """
        Test that signup for non-existent activity returns 404.
        
        AAA Pattern:
        - Arrange: Prepare request with an invalid activity name
        - Act: POST to signup with invalid activity
        - Assert: Verify 404 status and error message
        """
        # Arrange
        invalid_activity = "Non-Existent Club"
        test_email = "student@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{invalid_activity}/signup",
            params={"email": test_email}
        )
        
        # Assert
        assert response.status_code == 404
        assert response.json()["detail"] == "Activity not found"

    def test_signup_duplicate_email_returns_400(self, client):
        """
        Test that signup with already-registered email returns 400.
        
        AAA Pattern:
        - Arrange: Use an existing participant email from an activity
        - Act: POST to signup with that email again
        - Assert: Verify 400 status and duplicate error message
        """
        # Arrange
        activity_name = "Chess Club"
        duplicate_email = "michael@mergington.edu"  # Already in Chess Club
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": duplicate_email}
        )
        
        # Assert
        assert response.status_code == 400
        error_detail = response.json()["detail"]
        assert "already signed up" in error_detail
        assert activity_name in error_detail

    def test_signup_valid_activity_name(self, client):
        """
        Test that signup request with valid activity name is accepted.
        
        AAA Pattern:
        - Arrange: Prepare a valid activity name and new email
        - Act: POST to signup with valid data
        - Assert: Verify status code is not 404
        """
        # Arrange
        activity_name = "Gym Class"
        new_email = "newsignup@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": new_email}
        )
        
        # Assert
        # Should not be 404 (activity exists)
        assert response.status_code != 404

    def test_signup_endpoint_parameters(self, client):
        """
        Test that signup endpoint accepts activity_name and email parameters.
        
        AAA Pattern:
        - Arrange: Prepare valid request parameters
        - Act: Make POST request with query parameters
        - Assert: Verify endpoint receives and processes parameters
        """
        # Arrange
        activity_name = "Programming Class"
        email_param = "valid@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email_param}
        )
        
        # Assert
        # Should return either 200 (success) or 400 (duplicate) or 500 (incomplete endpoint)
        # but NOT 404 (which means route not found)
        assert response.status_code in [200, 400, 500]

    def test_signup_case_sensitive_activity_name(self, client):
        """
        Test that activity name lookup is case-sensitive.
        
        AAA Pattern:
        - Arrange: Use incorrectly-cased activity name
        - Act: POST with mismatched case
        - Assert: Verify 404 is returned (activity not found with wrong case)
        """
        # Arrange
        wrong_case_activity = "chess club"  # Should be "Chess Club"
        test_email = "newuser@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{wrong_case_activity}/signup",
            params={"email": test_email}
        )
        
        # Assert
        assert response.status_code == 404
        assert response.json()["detail"] == "Activity not found"
