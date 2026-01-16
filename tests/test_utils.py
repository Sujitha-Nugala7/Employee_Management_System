"""
Test suite for utility functions
Tests password hashing and security utilities
"""
import pytest
from utils.security import hash_password, verify_password


class TestPasswordHashing:
    """Test suite for password hashing utilities"""
    
    def test_hash_password_creates_hash(self):
        """Test that hash_password creates a hash"""
        password = "SecurePassword123!"
        hashed = hash_password(password)
        
        assert hashed is not None
        assert len(hashed) > 0
        assert hashed != password
    
    def test_hash_password_different_hashes(self):
        """Test that same password produces different hashes (bcrypt salt)"""
        password = "SecurePassword123!"
        hash1 = hash_password(password)
        hash2 = hash_password(password)
        
        # bcrypt should produce different hashes due to salt
        assert hash1 != hash2
    
    def test_verify_password_correct_password(self):
        """Test verifying correct password"""
        password = "SecurePassword123!"
        hashed = hash_password(password)
        
        assert verify_password(password, hashed) is True
    
    def test_verify_password_incorrect_password(self):
        """Test verifying incorrect password"""
        password = "SecurePassword123!"
        wrong_password = "WrongPassword456!"
        hashed = hash_password(password)
        
        assert verify_password(wrong_password, hashed) is False
    
    def test_verify_password_empty_password(self):
        """Test verifying with empty password"""
        password = "SecurePassword123!"
        hashed = hash_password(password)
        
        assert verify_password("", hashed) is False
    
    def test_verify_password_case_sensitive(self):
        """Test that password verification is case-sensitive"""
        password = "SecurePassword123!"
        hashed = hash_password(password)
        
        # Different case should fail
        assert verify_password("securepassword123!", hashed) is False
        assert verify_password("SECUREPASSWORD123!", hashed) is False
    
    def test_verify_hashed_password_special_characters(self):
        """Test password hashing with special characters"""
        password = "P@ssw0rd!#$%^&*()"
        hashed = hash_password(password)
        
        assert verify_password(password, hashed) is True
        assert verify_password("P@ssw0rd!#$%^&*(", hashed) is False
    
    def test_hash_password_unicode(self):
        """Test password hashing with unicode characters"""
        password = "Password123!@#ñáéíóú"
        hashed = hash_password(password)
        
        assert hashed is not None
        assert verify_password(password, hashed) is True
    
    def test_verify_password_with_spaces(self):
        """Test password with spaces"""
        password = "My Secure Password 123!"
        hashed = hash_password(password)
        
        assert verify_password(password, hashed) is True
        assert verify_password("MySecurePassword123!", hashed) is False
    
    def test_hash_password_very_long_password(self):
        """Test hashing very long password"""
        password = "a" * 500  # 500 character password
        hashed = hash_password(password)
        
        assert verify_password(password, hashed) is True
        assert verify_password("a" * 499, hashed) is False
    
    def test_password_hashing_consistency(self):
        """Test that verification is consistent across multiple calls"""
        password = "SecurePassword123!"
        hashed = hash_password(password)
        
        # Verify multiple times
        for _ in range(10):
            assert verify_password(password, hashed) is True
    
    def test_hash_password_empty_string(self):
        """Test hashing empty password"""
        password = ""
        hashed = hash_password(password)
        
        assert hashed is not None
        assert verify_password("", hashed) is True
        assert verify_password("notempty", hashed) is False


class TestSecurityIntegration:
    """Integration tests for security functions"""
    
    def test_password_hashing_in_user_context(self):
        """Test password hashing workflow similar to user creation"""
        # Simulate user registration
        user_password = "MySecurePass123!"
        user_email = "user@example.com"
        
        # Hash password before storing
        hashed_password = hash_password(user_password)
        
        # Simulate login verification
        login_password = "MySecurePass123!"
        is_valid = verify_password(login_password, hashed_password)
        
        assert is_valid is True
        assert hashed_password != user_password
    
    def test_password_verification_different_hashes(self):
        """Test that different hashes of same password verify correctly"""
        password = "TestPassword123!"
        
        # Create two hashes
        hash1 = hash_password(password)
        hash2 = hash_password(password)
        
        # Both should verify correctly even though they're different
        assert verify_password(password, hash1) is True
        assert verify_password(password, hash2) is True
        assert hash1 != hash2
    
    def test_multiple_user_passwords(self):
        """Test hashing passwords for multiple users"""
        users = [
            ("user1@example.com", "Pass1!"),
            ("user2@example.com", "Pass2!"),
            ("user3@example.com", "Pass3!"),
        ]
        
        hashed_users = {}
        
        # Hash passwords for all users
        for email, password in users:
            hashed_users[email] = hash_password(password)
        
        # Verify each user's password
        for email, password in users:
            assert verify_password(password, hashed_users[email]) is True
        
        # Cross-verify should fail
        for i, (email1, password1) in enumerate(users):
            for j, (email2, password2) in enumerate(users):
                if i != j:  # Different users
                    assert verify_password(password1, hashed_users[email2]) is False
