"""
Test suite for employee management endpoints
Tests CRUD operations for employees
"""
import pytest


class TestCreateEmployee:
    """Test suite for creating employees"""
    
    def test_create_employee_success(self, client, reset_db, auth_headers, test_employee_data):
        """Test successful employee creation"""
        response = client.post(
            "/api/employees/",
            json=test_employee_data,
            headers=auth_headers
        )
        
        # Check if status is 201 (Created)
        assert response.status_code == 201, f"Expected 201, got {response.status_code}: {response.json()}"
        data = response.json()
        assert data["success"] is True
        assert "successfully" in data["message"].lower()
        assert data["data"]["name"] == test_employee_data["name"]
        assert data["data"]["email"] == test_employee_data["email"]
        assert "EMP-" in data["data"]["employee_code"]
    
    def test_create_employee_without_auth(self, client, reset_db, test_employee_data):
        """Test creating employee without authentication fails"""
        response = client.post(
            "/api/employees/",
            json=test_employee_data
        )
        
        # Should fail without token (401 or 403)
        assert response.status_code in [401, 403]
    
    def test_create_employee_duplicate_email(self, client, reset_db, auth_headers, test_employee_data):
        """Test creating employee with duplicate email fails"""
        # Create first employee
        client.post(
            "/api/employees/",
            json=test_employee_data,
            headers=auth_headers
        )
        
        # Try to create with same email
        response = client.post(
            "/api/employees/",
            json=test_employee_data,
            headers=auth_headers
        )
        
        assert response.status_code == 400
        assert "already exists" in response.json()["detail"].lower()
    
    def test_create_employee_missing_name(self, client, reset_db, auth_headers):
        """Test creating employee with missing name"""
        response = client.post(
            "/api/employees/",
            json={
                "email": "test@example.com",
                "department": "Engineering",
                "role": "Engineer"
            },
            headers=auth_headers
        )
        
        assert response.status_code == 422  # Validation error
    
    def test_create_employee_missing_email(self, client, reset_db, auth_headers):
        """Test creating employee with missing email"""
        response = client.post(
            "/api/employees/",
            json={
                "name": "John Doe",
                "department": "Engineering",
                "role": "Engineer"
            },
            headers=auth_headers
        )
        
        assert response.status_code == 422  # Validation error
    
    def test_create_employee_auto_employee_code(self, client, reset_db, auth_headers, test_employee_data):
        """Test that employee code is auto-generated"""
        response = client.post(
            "/api/employees/",
            json=test_employee_data,
            headers=auth_headers
        )
        
        assert response.status_code == 201
        employee_code = response.json()["data"]["employee_code"]
        assert employee_code.startswith("EMP-")
        assert len(employee_code) == 12  # EMP-XXXXXXXX format
    
    def test_create_employee_auto_join_date(self, client, reset_db, auth_headers, test_employee_data):
        """Test that date_joined is auto-set"""
        from datetime import date
        response = client.post(
            "/api/employees/",
            json=test_employee_data,
            headers=auth_headers
        )
        
        assert response.status_code == 201
        date_joined = response.json()["data"]["date_joined"]
        assert date_joined == str(date.today())


class TestListEmployees:
    """Test suite for listing employees"""
    
    def test_list_employees_empty(self, client, reset_db, auth_headers):
        """Test listing employees when database is empty"""
        response = client.get(
            "/api/employees/",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert len(data["data"]) == 0
    
    def test_list_employees_success(self, client, reset_db, auth_headers, test_employee_data):
        """Test listing employees"""
        # Create multiple employees
        for i in range(3):
            emp_data = test_employee_data.copy()
            emp_data["email"] = f"emp{i}@example.com"
            emp_data["name"] = f"Employee {i}"
            resp = client.post(
                "/api/employees/",
                json=emp_data,
                headers=auth_headers
            )
            assert resp.status_code == 201, f"Failed to create employee: {resp.json()}"
        
        # List employees
        response = client.get(
            "/api/employees/",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert len(data["data"]) == 3
    
    def test_list_employees_pagination(self, client, reset_db, auth_headers, test_employee_data):
        """Test pagination when listing employees"""
        # Create 15 employees
        for i in range(15):
            emp_data = test_employee_data.copy()
            emp_data["email"] = f"emp{i}@example.com"
            emp_data["name"] = f"Employee {i}"
            client.post(
                "/api/employees/",
                json=emp_data,
                headers=auth_headers
            )
        
        # First page (page_size=10)
        response1 = client.get(
            "/api/employees/?page=1&page_size=10",
            headers=auth_headers
        )
        
        assert response1.status_code == 200
        assert len(response1.json()["data"]) == 10
        
        # Second page
        response2 = client.get(
            "/api/employees/?page=2&page_size=10",
            headers=auth_headers
        )
        
        assert response2.status_code == 200
        assert len(response2.json()["data"]) == 5
    
    def test_list_employees_filter_by_department(self, client, reset_db, auth_headers):
        """Test filtering employees by department"""
        # Create employees in different departments
        eng_emp = {
            "name": "Engineer",
            "email": "eng@example.com",
            "department": "Engineering",
            "role": "Engineer"
        }
        sales_emp = {
            "name": "Salesman",
            "email": "sales@example.com",
            "department": "Sales",
            "role": "Sales Rep"
        }
        
        client.post("/api/employees/", json=eng_emp, headers=auth_headers)
        client.post("/api/employees/", json=sales_emp, headers=auth_headers)
        
        # Filter by Engineering
        response = client.get(
            "/api/employees/?department=Engineering",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]) == 1
        assert data["data"][0]["department"] == "Engineering"
    
    def test_list_employees_filter_by_role(self, client, reset_db, auth_headers):
        """Test filtering employees by role"""
        emp1 = {
            "name": "Senior Engineer",
            "email": "senior@example.com",
            "department": "Engineering",
            "role": "Senior Engineer"
        }
        emp2 = {
            "name": "Junior Engineer",
            "email": "junior@example.com",
            "department": "Engineering",
            "role": "Junior Engineer"
        }
        
        client.post("/api/employees/", json=emp1, headers=auth_headers)
        client.post("/api/employees/", json=emp2, headers=auth_headers)
        
        # Filter by Senior Engineer
        response = client.get(
            "/api/employees/?role=Senior Engineer",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]) == 1
        assert data["data"][0]["role"] == "Senior Engineer"
    
    def test_list_employees_without_auth(self, client, reset_db):
        """Test listing employees without authentication fails"""
        response = client.get("/api/employees/")
        
        # Should fail without auth
        assert response.status_code in [401, 403]


class TestEmployeeIntegration:
    """Integration tests for employee management"""
    
    def test_create_and_list_employees(self, client, reset_db, auth_headers, test_employee_data):
        """Test creating and then listing employees"""
        # Create employee
        create_response = client.post(
            "/api/employees/",
            json=test_employee_data,
            headers=auth_headers
        )
        assert create_response.status_code == 201
        created_emp = create_response.json()["data"]
        
        # List employees
        list_response = client.get(
            "/api/employees/",
            headers=auth_headers
        )
        assert list_response.status_code == 200
        employees = list_response.json()["data"]
        
        # Verify created employee is in list
        assert len(employees) == 1
        assert employees[0]["id"] == created_emp["id"]
        assert employees[0]["name"] == created_emp["name"]
    
    def test_employee_code_uniqueness(self, client, reset_db, auth_headers, test_employee_data):
        """Test that each employee has unique code"""
        codes = set()
        
        for i in range(5):
            emp_data = test_employee_data.copy()
            emp_data["email"] = f"emp{i}@example.com"
            response = client.post(
                "/api/employees/",
                json=emp_data,
                headers=auth_headers
            )
            code = response.json()["data"]["employee_code"]
            codes.add(code)
        
        # All codes should be unique
        assert len(codes) == 5
    
    def test_multiple_users_can_create_employees(self, client, reset_db, test_employee_data):
        """Test that multiple authenticated users can create employees"""        
        # User 1
        user1_creds = {"email": "user1@example.com", "password": "Pass123!"}
        resp1 = client.post("/user/signup", json=user1_creds)
        
        if resp1.status_code != 200:
            pytest.skip("User 1 signup failed")
        
        user1_login = client.post("/user/login", json=user1_creds)
        if user1_login.status_code != 200:
            pytest.skip("User 1 login failed")
        
        user1_token = user1_login.json()["access_token"]
        user1_headers = {"Authorization": f"Bearer {user1_token}"}
        
        # User 2
        user2_creds = {"email": "user2@example.com", "password": "Pass456!"}
        resp2 = client.post("/user/signup", json=user2_creds)
        
        if resp2.status_code != 200:
            pytest.skip("User 2 signup failed")
        
        user2_login = client.post("/user/login", json=user2_creds)
        if user2_login.status_code != 200:
            pytest.skip("User 2 login failed")
        
        # User 1 creates employee
        emp1 = test_employee_data.copy()
        resp1 = client.post("/api/employees/", json=emp1, headers=user1_headers)
        assert resp1.status_code == 201
        
        # User 2 creates employee with same email (should fail - email is global unique)
        resp2 = client.post("/api/employees/", json=emp1, headers=user2_headers)
        assert resp2.status_code == 400  # Email already exists
        
        # User 2 creates employee with different email (should succeed)
        emp2 = test_employee_data.copy()
        emp2["email"] = "different@example.com"
        resp3 = client.post("/api/employees/", json=emp2, headers=user2_headers)
        assert resp3.status_code == 201
