# Employee Management Service - Startup Guide

Complete step-by-step instructions to get the Employee Management Service up and running on your machine.

---

## Table of Contents

1. [System Requirements](#system-requirements)
2. [Prerequisites Installation](#prerequisites-installation)
3. [Project Setup](#project-setup)
4. [Database Configuration](#database-configuration)
5. [Application Startup](#application-startup)
6. [Testing the API](#testing-the-api)
7. [Troubleshooting](#troubleshooting)

---

## System Requirements

- **OS**: Windows 10/11, macOS, or Linux
- **Python**: 3.8 or higher
- **PostgreSQL**: 12 or higher
- **RAM**: Minimum 2GB (4GB recommended)
- **Disk Space**: Minimum 500MB
- **Network**: Internet connection (for pip package downloads)

---

## Prerequisites Installation

### Step 1: Install Python

#### Windows
1. Download from https://www.python.org/downloads/
2. Run the installer
3. **IMPORTANT**: Check "Add Python to PATH"
4. Click "Install Now"

**Verify installation:**
```bash
python --version
pip --version
```

#### macOS
```bash
# Using Homebrew (recommended)
brew install python@3.11

# Or download from https://www.python.org/downloads/
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv
```

---

### Step 2: Install PostgreSQL

#### Windows
1. Download from https://www.postgresql.org/download/windows/
2. Run the installer
3. Set password for `postgres` user (remember this!)
4. Accept default port: 5432
5. Complete installation

**Verify installation:**
```bash
psql --version
```

#### macOS
```bash
# Using Homebrew
brew install postgresql
brew services start postgresql

# Or download from https://www.postgresql.org/download/macosx/
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install postgresql postgresql-contrib
sudo service postgresql start

# Verify
sudo -u postgres psql --version
```

---

### Step 3: Install Git (Optional but recommended)

For version control and cloning the repository.

**Windows/macOS/Linux:**
Download from https://git-scm.com/

---

## Project Setup

### Step 1: Navigate to Project Directory

```bash
cd C:\Desktop\HABOTConnect\employee_management
```

Or if cloning from a repository:
```bash
git clone <repository-url>
cd employee_management
```

---

### Step 2: Create Virtual Environment

A virtual environment isolates project dependencies from system Python.

#### Windows

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# You should see (venv) prefix in your terminal
# Example: (venv) C:\Desktop\HABOTConnect\employee_management>
```

#### macOS / Linux

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# You should see (venv) prefix in your terminal
# Example: (venv) user@machine:~/employee_management$
```

**Important**: Always ensure the virtual environment is activated before running any commands. Look for `(venv)` prefix in your terminal.

---

### Step 3: Upgrade pip

Ensure you have the latest pip version:

```bash
# Windows
python -m pip install --upgrade pip

# macOS / Linux
python3 -m pip install --upgrade pip
```

---

### Step 4: Install Python Dependencies

Install all required packages from `requirements.txt`:

```bash
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed fastapi uvicorn sqlalchemy pydantic python-dotenv ...
```

**Verify installation:**
```bash
pip list
```

---

## Database Configuration

### Step 1: Create PostgreSQL Database

Open PostgreSQL command prompt or terminal:

#### Windows (PowerShell)
```powershell
# Start PostgreSQL interactive terminal
psql -U postgres

# Inside psql prompt:
postgres=# CREATE DATABASE employee_management;
postgres=# \q
```

#### macOS / Linux (Terminal)
```bash
# Create database
createdb -U postgres employee_management

# Or using psql
psql -U postgres
# Inside psql:
postgres=# CREATE DATABASE employee_management;
postgres=# \q
```

**Verify database creation:**
```bash
psql -U postgres -l
```

You should see `employee_management` in the list.

---

### Step 2: Create .env File

Create a configuration file in the project root directory.

#### Windows
1. Open Notepad or VS Code
2. Create a new file
3. Save as `.env` in `C:\Desktop\HABOTConnect\employee_management\`

#### macOS / Linux
```bash
touch .env
```

---

### Step 3: Configure Environment Variables

Add the following content to your `.env` file:

```env
# PostgreSQL Database Configuration
DATABASE_URL=postgresql://postgres:your_postgres_password@localhost:5432/employee_management

# JWT Configuration
JWT_SECRET_KEY=your-super-secret-key-minimum-32-characters-change-this-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Configuration Explanations:**

| Variable | Description | Example |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://postgres:mypassword@localhost:5432/employee_management` |
| `JWT_SECRET_KEY` | Secret for signing JWT tokens | `super-secret-key-xyz123abc...` |
| `JWT_ALGORITHM` | Token signing algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token validity period | `30` (minutes) |

** IMPORTANT Security Notes:**
- Replace `your_postgres_password` with your actual PostgreSQL password set during installation
- Use a strong, random `JWT_SECRET_KEY` 
- Never commit `.env` to version control
- Add `.env` to `.gitignore`

---

### Step 4: Verify Database Connection

```bash
# Test the connection (while in project directory)
python -c "from config import settings; print(f'Database URL: {settings.DATABASE_URL}')"
```

---

## Application Startup

### Step 1: Start the Server

#### Option A: Using Uvicorn (Recommended for Development)

```bash
# Make sure virtual environment is activated (check for (venv) prefix)
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Expected output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

#### Option B: Using Windows Batch Script

Windows users can use the provided `start.bat`:

```bash
# Simply double-click start.bat or run:
start.bat
```

#### Option C: Using Python Module

```bash
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

---

### Step 2: Verify Server is Running

Open your browser and navigate to:

- **Interactive API Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc
- **API Base URL**: http://localhost:8000

You should see the Swagger UI documentation interface.

---

## Testing the API

### Workflow: Complete Example from Registration to Employee Creation

#### Test 1: User Registration

```bash
curl -X POST "http://localhost:8000/user/signup" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "testuser@example.com",
    "password": "SecurePassword123!"
  }'
```

**Expected Response:**
```json
{
  "success": true,
  "message": "User created successfully",
  "data": null
}
```

---

#### Test 2: User Login

```bash
curl -X POST "http://localhost:8000/user/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "testuser@example.com",
    "password": "SecurePassword123!"
  }'
```

**Expected Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Save the `access_token` for next step!**

---

#### Test 3: Create Employee

Replace `<ACCESS_TOKEN>` with token from login response:

```bash
curl -X POST "http://localhost:8000/api/employees/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -d '{
    "name": "John Doe",
    "email": "john.doe@example.com",
    "department": "Engineering",
    "role": "Senior Software Engineer"
  }'
```

**Expected Response:**
```json
{
  "success": true,
  "message": "Employee created successfully",
  "data": {
    "id": 1,
    "employee_code": "EMP-A1B2C3D4",
    "name": "John Doe",
    "email": "john.doe@example.com",
    "department": "Engineering",
    "role": "Senior Software Engineer",
    "date_joined": "2026-01-16"
  }
}
```

---

#### Test 4: List Employees

```bash
curl -X GET "http://localhost:8000/api/employees/?page=1&page_size=10" \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

**Expected Response:**
```json
{
  "success": true,
  "message": "Employees retrieved successfully",
  "data": [
    {
      "id": 1,
      "employee_code": "EMP-A1B2C3D4",
      "name": "John Doe",
      "email": "john.doe@example.com",
      "department": "Engineering",
      "role": "Senior Software Engineer",
      "date_joined": "2026-01-16"
    }
  ]
}
```

---

### Using Swagger UI (Browser-Based Testing)

For easier testing without curl:

1. Open http://localhost:8000/docs in your browser
2. Click on the endpoint (e.g., `POST /user/signup`)
3. Click "Try it out"
4. Enter request data
5. Click "Execute"
6. View response

This is recommended for beginners.

---

## Stopping the Server

### In Terminal
Press `Ctrl+C` to stop the running server.

```bash
# Server will stop
^C
INFO:     Shutdown complete
```

### Deactivate Virtual Environment

```bash
# Windows
deactivate

# macOS / Linux
deactivate
```

---

## Daily Startup Commands (Quick Reference)

### Windows
```bash
# 1. Navigate to project
cd C:\Desktop\HABOTConnect\employee_management

# 2. Activate virtual environment
venv\Scripts\activate

# 3. Start server
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# 4. Open browser: http://localhost:8000/docs
```

### macOS / Linux
```bash
# 1. Navigate to project
cd ~/path/to/employee_management

# 2. Activate virtual environment
source venv/bin/activate

# 3. Start server
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# 4. Open browser: http://localhost:8000/docs
```

---

## Troubleshooting

### Issue: "Python command not found"

**Solution:**
- Verify Python is installed: `python --version`
- Ensure Python is added to PATH
- Use `python3` instead of `python` on macOS/Linux

---

### Issue: "Virtual environment not activating"

**Solution:**
- Windows: Ensure you're in PowerShell or CMD, not another shell
- macOS/Linux: Source the activation script: `source venv/bin/activate`
- Check for spaces in path names

---

### Issue: "Database connection refused"

**Solution:**
```bash
# Verify PostgreSQL is running
# Windows: Services app → PostgreSQL → Check Status
# macOS: brew services list (should show postgresql started)
# Linux: sudo service postgresql status

# Verify DATABASE_URL in .env:
# postgresql://postgres:PASSWORD@localhost:5432/employee_management

# Test connection:
psql -U postgres -d employee_management
```

---

### Issue: "Port 8000 already in use"

**Solution:**
- Kill process using port 8000:
  ```bash
  # Windows
  netstat -ano | findstr :8000
  taskkill /PID <PID> /F
  
  # macOS/Linux
  lsof -ti:8000 | xargs kill -9
  ```
- Or use different port: `uvicorn main:app --port 8001`

---

### Issue: "ModuleNotFoundError" during startup

**Solution:**
```bash
# Ensure virtual environment is activated (look for (venv) prefix)
pip install -r requirements.txt

# Verify installation
pip list
```

---

### Issue: "Invalid JWT secret key"

**Solution:**
- Verify `.env` file is in project root
- Check `JWT_SECRET_KEY` is at least 32 characters
- Reload terminal after changing `.env`

---

### Issue: "Email already exists" error

**Solution:**
- Use unique email addresses for testing
- To reset database (⚠️ deletes all data):
  ```bash
  psql -U postgres -d employee_management -c "DROP TABLE IF EXISTS employees; DROP TABLE IF EXISTS users;"
  ```

---

## Next Steps

1. **Read the API Documentation** - Open http://localhost:8000/docs
2. **Explore Code** - Check `/routes` and `/models` directories
3. **Test All Endpoints** - Use Swagger UI or curl
4. **Review Configuration** - Understand settings in `config.py`
5. **Check Logs** - Watch server logs for errors/warnings

---

## Useful Commands Reference

```bash
# Virtual Environment
python -m venv venv                 # Create venv
venv\Scripts\activate               # Activate (Windows)
source venv/bin/activate           # Activate (macOS/Linux)
deactivate                         # Deactivate

# Package Management
pip install -r requirements.txt    # Install dependencies
pip list                           # List installed packages
pip freeze > requirements.txt      # Update requirements

# Database
psql -U postgres                   # Connect to PostgreSQL
createdb -U postgres employee_management  # Create database
psql -U postgres -d employee_management   # Connect to database

# Server
uvicorn main:app --reload                    # Development server
uvicorn main:app --host 0.0.0.0 --port 8000 # Specify host/port
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app  # Production

# Testing
curl -X POST http://localhost:8000/user/signup ...  # Test endpoints
```

---

## Getting Help

- **API Documentation**: http://localhost:8000/docs
- **FastAPI Official Docs**: https://fastapi.tiangolo.com/
- **PostgreSQL Documentation**: https://www.postgresql.org/docs/
- **Python Virtual Environments**: https://docs.python.org/3/tutorial/venv.html

---

**Last Updated**: January 2026  
**Version**: 1.0  
**Status**: Ready for Production Setup
