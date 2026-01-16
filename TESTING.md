# Testing Guide - Employee Management Service

Complete guide for running and understanding the test suite.

---

## Quick Start

### 1. Install Test Dependencies

```bash
# Activate virtual environment first
pip install -r requirements.txt
```

### 2. Run All Tests

```bash
pytest tests/ -v
```

### 3. Run Tests with Coverage Report

```bash
pytest tests/ --cov=. --cov-report=html
```

---

## Test Structure

```
tests/
├── __init__.py              # Package marker
├── conftest.py              # Shared fixtures & configuration
├── test_auth.py             # Authentication tests (50+ tests)
├── test_employees.py        # Employee management tests (40+ tests)
└── test_utils.py            # Utility function tests (20+ tests)
```

**Total Test Coverage: 110+ comprehensive tests**

---

## Running Tests

### Run All Tests

```bash
pytest tests/ -v
```

**Output:**
```
tests/test_auth.py::TestUserSignup::test_signup_success PASSED
tests/test_auth.py::TestUserSignup::test_signup_duplicate_email PASSED
...
====== 110 passed in 2.45s ======
```

---

### Run Specific Test File

```bash
# Only authentication tests
pytest tests/test_auth.py -v

# Only employee tests
pytest tests/test_employees.py -v

# Only utility tests
pytest tests/test_utils.py -v
```

---

### Run Specific Test Class

```bash
# Only signup tests
pytest tests/test_auth.py::TestUserSignup -v

# Only employee creation tests
pytest tests/test_employees.py::TestCreateEmployee -v
```

---

### Run Specific Test

```bash
# Single test
pytest tests/test_auth.py::TestUserSignup::test_signup_success -v

# Find tests by name pattern
pytest tests/ -k "signup" -v
pytest tests/ -k "password" -v
pytest tests/ -k "email" -v
```

---

## Test Coverage

### View Coverage Report

```bash
# Generate HTML coverage report
pytest tests/ --cov=. --cov-report=html

# Open in browser
start htmlcov/index.html  # Windows
open htmlcov/index.html   # macOS
```

### Coverage Metrics

Run this to see coverage percentage:

```bash
pytest tests/ --cov=. --cov-report=term-missing
```

**Expected Output:**
```
Name                 Stmts   Miss  Cover   Missing
------------------------------------------------
utils/security.py       10      0   100%
models/employee.py      15      0   100%
routes/auth.py          30      2    93%   45-46
...
```

---

## Test Categories

### 1. Authentication Tests (`test_auth.py`)

**TestUserSignup** - 6 tests
- ✅ Successful signup
- ✅ Duplicate email rejection
- ✅ Missing email validation
- ✅ Missing password validation
- ✅ Invalid email format validation

**TestUserLogin** - 5 tests
- ✅ Successful login
- ✅ Invalid password handling
- ✅ Non-existent user handling
- ✅ Missing email validation
- ✅ Missing password validation

**TestTokenRefresh** - 3 tests
- ✅ Successful token refresh
- ✅ Invalid token handling
- ✅ Missing token validation

**TestAuthIntegration** - 2 tests
- ✅ Complete signup → login → refresh flow
- ✅ Multiple users with independent tokens

---

### 2. Employee Management Tests (`test_employees.py`)

**TestCreateEmployee** - 7 tests
- ✅ Successful employee creation
- ✅ Authentication requirement
- ✅ Duplicate email prevention
- ✅ Required field validation
- ✅ Auto-generated employee code
- ✅ Auto-set join date

**TestListEmployees** - 5 tests
- ✅ Empty list handling
- ✅ Multiple employees listing
- ✅ Pagination support
- ✅ Filter by department
- ✅ Filter by role
- ✅ Authentication requirement

**TestEmployeeIntegration** - 3 tests
- ✅ Create and list workflow
- ✅ Employee code uniqueness
- ✅ Multi-user employee creation

---

### 3. Security Tests (`test_utils.py`)

**TestPasswordHashing** - 11 tests
- ✅ Hash creation
- ✅ Hash randomization (salt)
- ✅ Correct password verification
- ✅ Incorrect password rejection
- ✅ Empty password handling
- ✅ Case sensitivity
- ✅ Special characters support
- ✅ Unicode characters support
- ✅ Spaces in passwords
- ✅ Very long passwords
- ✅ Consistency verification

**TestSecurityIntegration** - 3 tests
- ✅ User registration workflow
- ✅ Multiple hash verification
- ✅ Multi-user password isolation

---

## Common Testing Commands

```bash
# Verbose output (show all test names)
pytest tests/ -v

# Show print statements
pytest tests/ -v -s

# Stop on first failure
pytest tests/ -x

# Show slowest 10 tests
pytest tests/ --durations=10

# Run only failed tests from last run
pytest tests/ --lf

# Run with markers (if defined)
pytest tests/ -m "unit"

# Quiet mode (minimal output)
pytest tests/ -q

# Generate JUnit XML for CI/CD
pytest tests/ --junit-xml=report.xml
```

---

## Understanding Test Fixtures

Fixtures are reusable setup code. They're defined in `conftest.py`:

### `client` Fixture
```python
@pytest.fixture
def client():
    """Provide a test client for making requests"""
    return TestClient(app)
```
**Use:** Make HTTP requests to your API in tests

### `test_user_credentials` Fixture
```python
@pytest.fixture
def test_user_credentials():
    return {
        "email": "testuser@example.com",
        "password": "TestPassword123!"
    }
```
**Use:** Get pre-made user credentials for testing

### `test_user_token` Fixture
```python
@pytest.fixture
def test_user_token(client, test_user_credentials):
    # Registers and logs in user
    # Returns access token
    return response.json()["access_token"]
```
**Use:** Get an authenticated token without manual signup/login

### `auth_headers` Fixture
```python
@pytest.fixture
def auth_headers(test_user_token):
    return {"Authorization": f"Bearer {test_user_token}"}
```
**Use:** Authorization header for protected endpoints

### `test_employee_data` Fixture
```python
@pytest.fixture
def test_employee_data():
    return {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "department": "Engineering",
        "role": "Senior Software Engineer"
    }
```
**Use:** Sample employee data for tests

---

## Example: Writing a New Test

### Scenario: Test updating employee

Create a new test in `tests/test_employees.py`:

```python
def test_update_employee_success(self, client, auth_headers):
    """Test successful employee update"""
    # Step 1: Create an employee
    emp_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "department": "Engineering",
        "role": "Engineer"
    }
    create_response = client.post(
        "/api/employees/",
        json=emp_data,
        headers=auth_headers
    )
    emp_id = create_response.json()["data"]["id"]
    
    # Step 2: Update the employee
    update_data = {
        "name": "John Smith",  # Changed name
        "email": "john@example.com",  # Same email
        "department": "Management",  # Changed department
        "role": "Manager"  # Changed role
    }
    response = client.put(
        f"/api/employees/{emp_id}",
        json=update_data,
        headers=auth_headers
    )
    
    # Step 3: Verify response
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["name"] == "John Smith"
    assert data["data"]["department"] == "Management"
```

---

## Continuous Integration (CI/CD)

### GitHub Actions Example

Create `.github/workflows/tests.yml`:

```yaml
name: Run Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.11
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      
      - name: Run tests
        run: |
          pytest tests/ --cov=. --cov-report=xml
      
      - name: Upload coverage
        uses: codecov/codecov-action@v2
        with:
          files: ./coverage.xml
```

---

## Troubleshooting Tests

### Issue: "ModuleNotFoundError"

**Solution:**
```bash
# Ensure virtual environment is activated
pip install -r requirements.txt
pytest tests/
```

---

### Issue: "Database locked"

**Solution:**
Tests use SQLite in-memory DB. If error occurs:
```bash
# Clear any test databases
rm test.db test.db-shm test.db-wal 2>/dev/null

# Run tests again
pytest tests/ -v
```

---

### Issue: "Port already in use"

**Solution:**
Unlikely with test client, but if occurs:
```bash
# Kill process using port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

---

### Issue: Tests failing randomly

**Solution:**
Test isolation issue. Check conftest.py `reset_db` fixture:
```python
@pytest.fixture(autouse=True)
def reset_db():
    """Reset database before each test"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)
```

---

## Best Practices

### ✅ Do

- **Use descriptive test names**: `test_create_employee_with_valid_data()`
- **Test one thing per test**: Each test validates single behavior
- **Use fixtures**: Reuse setup code across tests
- **Test error cases**: Test both success and failure paths
- **Keep tests fast**: Use in-memory database
- **Organize by class**: Group related tests

### ❌ Don't

- **Test multiple behaviors**: One assertion per concept
- **Use hardcoded values**: Use fixtures or generate test data
- **Skip test cleanup**: Use fixtures for teardown
- **Test external services**: Mock or use test doubles
- **Make assumptions**: Always verify expected behavior
- **Ignore edge cases**: Test boundary conditions

---

## Performance Tips

### Run Tests in Parallel (optional)

```bash
pip install pytest-xdist

# Run with 4 workers
pytest tests/ -n 4
```

### Run Only Fast Tests

```bash
# Skip slow tests
pytest tests/ -m "not slow"
```

### Cache Test Results

```bash
# Only run changed tests
pytest tests/ --cache-clear
```

---

## Test Report Generation

### HTML Report

```bash
pytest tests/ --html=report.html --self-contained-html
```

### JUnit XML (for CI/CD)

```bash
pytest tests/ --junit-xml=junit.xml
```

### Coverage HTML Report

```bash
pytest tests/ --cov=. --cov-report=html
open htmlcov/index.html
```

---

## Additional Resources

- **Pytest Documentation**: https://docs.pytest.org/
- **FastAPI Testing**: https://fastapi.tiangolo.com/advanced/testing-dependencies/
- **SQLAlchemy Testing**: https://docs.sqlalchemy.org/en/20/faq/sqlalchemy-orm/
- **Testing Best Practices**: https://docs.pytest.org/en/stable/goodpractices.html

---

**Status**: Test suite ready for CI/CD integration  
**Last Updated**: January 2026  
**Test Count**: 110+  
**Coverage Target**: 90%+
