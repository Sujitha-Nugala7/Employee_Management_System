"""
Test suite for user authentication endpoints
Tests signup, login, and token refresh functionality
"""
import pytest


class TestUserSignup:
    """Test suite for user registration"""
    
    def test_signup_success(self, client, reset_db, test_user_credentials):
        """Test successful user registration"""
        response = client.post(
            "/user/signup",
            json=test_user_credentials
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
    
    def test_signup_duplicate_email(self, client, reset_db, test_user_credentials):
        """Test signup with duplicate email fails"""
        # First signup
        resp1 = client.post(
            "/user/signup",
            json=test_user_credentials
        )
        assert resp1.status_code == 200
        
        # Second signup with same email should fail
        resp2 = client.post(
            "/user/signup",
            json=test_user_credentials
        )
        
        assert resp2.status_code == 400
    
    def test_signup_missing_email(self, client, reset_db):
        """Test signup with missing email"""
        response = client.post(
            "/user/signup",
            json={"password": "TestPassword123!"}
        )
        
        # API returns 400 for validation errors
        assert response.status_code == 400
    
    def test_signup_missing_password(self, client, reset_db):
        """Test signup with missing password"""
        response = client.post(
            "/user/signup",
            json={"email": "test@example.com"}
        )
        
        # API returns 400 for validation errors
        assert response.status_code == 400
    
    def test_signup_invalid_email_format(self, client, reset_db):
        """Test signup with invalid email format"""
        response = client.post(
            "/user/signup",
            json={
                "email": "invalid-email",
                "password": "TestPassword123!"
            }
        )
        
        # API returns 400 for validation errors
        assert response.status_code == 400


class TestUserLogin:
    """Test suite for user login"""
    
    def test_login_success(self, client, reset_db, test_user_credentials):
        """Test successful login"""
        # Register user first
        signup_resp = client.post(
            "/user/signup",
            json=test_user_credentials
        )
        assert signup_resp.status_code == 200
        
        # Login
        response = client.post(
            "/user/login",
            json=test_user_credentials
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert "refresh_token" in data
        assert data["token_type"] == "bearer"
    
    def test_login_invalid_password(self, client, reset_db, test_user_credentials):
        """Test login with incorrect password"""
        # Register user
        client.post(
            "/user/signup",
            json=test_user_credentials
        )
        
        # Try login with wrong password
        response = client.post(
            "/user/login",
            json={
                "email": test_user_credentials["email"],
                "password": "WrongPassword123!"
            }
        )
        
        assert response.status_code == 401
    
    def test_login_nonexistent_user(self, client, reset_db):
        """Test login with non-existent email"""
        response = client.post(
            "/user/login",
            json={
                "email": "nonexistent@example.com",
                "password": "SomePassword123!"
            }
        )
        
        assert response.status_code == 401
    
    def test_login_missing_email(self, client, reset_db):
        """Test login with missing email"""
        response = client.post(
            "/user/login",
            json={"password": "TestPassword123!"}
        )
        
        # API returns 400 for validation errors
        assert response.status_code == 400
    
    def test_login_missing_password(self, client, reset_db):
        """Test login with missing password"""
        response = client.post(
            "/user/login",
            json={"email": "test@example.com"}
        )
        
        # API returns 400 for validation errors
        assert response.status_code == 400


class TestTokenRefresh:
    """Test suite for token refresh functionality"""
    
    def test_refresh_token_success(self, client, reset_db, test_user_credentials):
        """Test successful token refresh"""
        # Register and login
        client.post(
            "/user/signup",
            json=test_user_credentials
        )
        
        login_response = client.post(
            "/user/login",
            json=test_user_credentials
        )
        
        assert login_response.status_code == 200
        refresh_token = login_response.json()["refresh_token"]
        
        # Refresh the token
        response = client.post(
            "/user/refresh",
            json={"refresh_token": refresh_token}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert len(data["access_token"]) > 0
    
    def test_refresh_token_invalid(self, client, reset_db):
        """Test refresh with invalid token"""
        response = client.post(
            "/user/refresh",
            json={"refresh_token": "invalid.token.here"}
        )
        
        # API returns 400 for invalid tokens
        assert response.status_code == 400
    
    def test_refresh_token_missing(self, client, reset_db):
        """Test refresh with missing token"""
        response = client.post(
            "/user/refresh",
            json={}
        )
        
        # API returns 400 for missing required fields
        assert response.status_code == 400


class TestAuthIntegration:
    """Integration tests for authentication flow"""
    
    def test_complete_auth_flow(self, client, reset_db, test_user_credentials):
        """Test complete signup -> login -> refresh flow"""
        # Step 1: Signup
        signup_response = client.post(
            "/user/signup",
            json=test_user_credentials
        )
        assert signup_response.status_code == 200
        
        # Step 2: Login
        login_response = client.post(
            "/user/login",
            json=test_user_credentials
        )
        assert login_response.status_code == 200
        access_token = login_response.json()["access_token"]
        refresh_token = login_response.json()["refresh_token"]
        
        # Step 3: Refresh token
        refresh_response = client.post(
            "/user/refresh",
            json={"refresh_token": refresh_token}
        )
        assert refresh_response.status_code == 200
        new_access_token = refresh_response.json()["access_token"]
        assert new_access_token != access_token
    
    def test_multiple_users_independent_tokens(self, client, reset_db):
        """Test that different users have independent tokens"""
        # User 1
        user1_creds = {"email": "user1@example.com", "password": "Pass123!"}
        resp1 = client.post("/user/signup", json=user1_creds)
        assert resp1.status_code == 200
        
        user1_login = client.post("/user/login", json=user1_creds)
        assert user1_login.status_code == 200
        user1_token = user1_login.json()["access_token"]
        
        # User 2
        user2_creds = {"email": "user2@example.com", "password": "Pass456!"}
        resp2 = client.post("/user/signup", json=user2_creds)
        assert resp2.status_code == 200
        
        user2_login = client.post("/user/login", json=user2_creds)
        assert user2_login.status_code == 200
        user2_token = user2_login.json()["access_token"]
        
        # Tokens should be different
        assert user1_token != user2_token
