# Employee Management Service

A robust, production-ready REST API for managing employee records with built-in authentication, authorization, and comprehensive data validation.

## Overview

This service provides a complete employee management system built with FastAPI, featuring JWT-based authentication, SQLAlchemy ORM integration, and comprehensive error handling. It's designed to handle employee CRUD operations with enterprise-grade security and scalability.

## Key Features

- **User Authentication**: Secure signup/login with JWT tokens (access & refresh tokens)
- **Employee Management**: Full CRUD operations for employee records
- **Role-Based Access Control**: Protected endpoints requiring user authentication
- **Auto-Generated Employee Codes**: Unique identifiers (EMP-XXXXXXXX) for each employee
- **Advanced Filtering**: Filter employees by department, role, and pagination support
- **Request Validation**: Pydantic-based schema validation with detailed error responses
- **Database Persistence**: PostgreSQL integration with SQLAlchemy ORM
- **Password Security**: bcrypt hashing for secure password storage
- **Comprehensive Error Handling**: Custom exception handlers with meaningful error messages

## Technology Stack

| Component | Technology |
|-----------|------------|
| Framework | FastAPI 0.128.0 |
| Web Server | Uvicorn 0.40.0 |
| ORM | SQLAlchemy 2.0.45 |
| Database | PostgreSQL |
| Authentication | JWT (python-jose) |
| Password Hashing | bcrypt |
| Data Validation | Pydantic 2.12.5 |
| Environment Config | python-dotenv |

## Project Structure

```
employee_management/
├── auth/                      # Authentication & JWT logic
│   ├── dependencies.py        # Dependency injection for auth
│   ├── jwt.py                # JWT token creation/verification
│   └── __pycache__/
├── models/                    # SQLAlchemy database models
│   ├── employee.py           # Employee model definition
│   ├── user.py               # User model definition
│   └── __pycache__/
├── routes/                    # API endpoint handlers
│   ├── auth.py               # User signup/login/refresh endpoints
│   ├── employee.py           # Employee CRUD endpoints
│   └── __pycache__/
├── schemas/                   # Pydantic validation schemas
│   ├── employee.py           # Employee request/response schemas
│   ├── response.py           # Standard API response format
│   ├── user.py               # User authentication schemas
│   └── __pycache__/
├── utils/                     # Utility functions
│   ├── security.py           # Password hashing utilities
│   └── __pycache__/
├── config.py                 # Settings & configuration management
├── database.py               # Database connection & session factory
├── exceptions.py             # Custom exception handlers
├── main.py                   # FastAPI application entry point
├── requirements.txt          # Python dependencies
├── start.bat                 # Windows batch startup script
├── START.md                  # Startup guide with instructions
└── README.md                 # This file
```

## API Endpoints

### Authentication Routes (`/user`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/user/signup` | Register new user | No |
| POST | `/user/login` | User login (returns access & refresh tokens) | No |
| POST | `/user/refresh` | Refresh access token | No |

### Employee Routes (`/api/employees`)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/employees/` | Create new employee | Yes |
| GET | `/api/employees/` | List employees with filtering & pagination | Yes |
| GET | `/api/employees/{id}` | Get employee details | Yes |
| PUT | `/api/employees/{id}` | Update employee | Yes |
| DELETE | `/api/employees/{id}` | Delete employee | Yes |

## Environment Configuration

Create a `.env` file in the project root with the following variables:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/employee_management
JWT_SECRET_KEY=your-secret-key-min-32-characters-for-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Configuration Details

- **DATABASE_URL**: PostgreSQL connection string. Format: `postgresql://user:password@host:port/database`
- **JWT_SECRET_KEY**: Secret key for signing JWT tokens. Use a strong, random string (minimum 32 characters for production)
- **JWT_ALGORITHM**: Algorithm for JWT token signing (default: HS256)
- **ACCESS_TOKEN_EXPIRE_MINUTES**: Token expiration time in minutes (default: 30)

## Getting Started

### Prerequisites

- Python 3.8+
- PostgreSQL 12+
- pip (Python package manager)

### Quick Start

1. **Clone or navigate to the project directory**
   ```bash
   cd employee_management
   ```

2. **Create and activate a virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Create a `.env` file (see Environment Configuration section above)

5. **Start the application**
   ```bash
   # Using uvicorn directly
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   
   # Or using the provided batch script (Windows)
   start.bat
   ```

6. **Access the API**
   - API: http://localhost:8000
   - Interactive Docs: http://localhost:8000/docs
   - Alternative Docs: http://localhost:8000/redoc

## Usage Examples

### 1. User Registration

```bash
curl -X POST "http://localhost:8000/user/signup" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "SecurePassword123!"
  }'
```

### 2. User Login

```bash
curl -X POST "http://localhost:8000/user/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "SecurePassword123!"
  }'
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 3. Create Employee

```bash
curl -X POST "http://localhost:8000/api/employees/" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "department": "Engineering",
    "role": "Software Engineer"
  }'
```

### 4. List Employees with Filtering

```bash
curl -X GET "http://localhost:8000/api/employees/?page=1&page_size=10&department=Engineering" \
  -H "Authorization: Bearer <ACCESS_TOKEN>"
```

## Development Guidelines

### Code Organization

- **Models**: Define database schema in the `models/` directory
- **Schemas**: Define request/response validation in the `schemas/` directory
- **Routes**: Implement API endpoints in the `routes/` directory
- **Utils**: Place reusable functions in the `utils/` directory
- **Auth**: Authentication logic centralized in the `auth/` directory

### Adding New Features

1. Create the SQLAlchemy model in `models/`
2. Define Pydantic schemas in `schemas/`
3. Implement route handlers in `routes/`
4. Add database migrations if schema changes
5. Test endpoints using FastAPI's interactive docs

### Password Hashing

Always use the `hash_password()` function from `utils/security.py` when storing passwords:
```python
from utils.security import hash_password
hashed = hash_password(plain_password)
```

### JWT Token Handling

- Access tokens are short-lived (default: 30 minutes)
- Use refresh tokens to obtain new access tokens
- Store tokens securely on the client side
- Always validate tokens before processing protected endpoints

## Error Handling

The API returns standardized error responses:

```json
{
  "success": false,
  "message": "Email already exists",
  "data": null
}
```

Common HTTP Status Codes:
- `200`: Success
- `201`: Created
- `400`: Bad Request (validation errors)
- `401`: Unauthorized (authentication failed)
- `404`: Not Found
- `500`: Internal Server Error

## Database Management

### Creating Tables

Tables are automatically created on application startup via SQLAlchemy's `Base.metadata.create_all()`.



```

## Deployment

### Production Checklist

- [ ] Set `JWT_SECRET_KEY` to a strong, random value
- [ ] Use environment-specific `.env` files
- [ ] Configure PostgreSQL with proper backups
- [ ] Run behind a reverse proxy (nginx, Apache)
- [ ] Enable HTTPS/SSL
- [ ] Set appropriate CORS policies
- [ ] Configure logging for monitoring
- [ ] Use production ASGI server (Gunicorn + Uvicorn)
- [ ] Implement rate limiting
- [ ] Set up database connection pooling

### Running with Gunicorn (Production)

```bash
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app --bind 0.0.0.0:8000
```

## Troubleshooting

### Database Connection Issues
- Verify PostgreSQL is running
- Check DATABASE_URL format in `.env`
- Ensure database user has proper permissions

### JWT Token Errors
- Verify `JWT_SECRET_KEY` is set correctly
- Check token hasn't expired
- Ensure token is passed in `Authorization: Bearer <token>` format

### Port Already in Use
- Change port: `uvicorn main:app --port 8040`
- Or kill the process using port 8000

## Contributing

1. Follow PEP 8 style guidelines
2. Add docstrings to functions and classes
3. Write tests for new functionality
4. Update this README for new features

## Support & Documentation

- **API Documentation**: http://localhost:8000/docs (Swagger UI)
- **Alternative Docs**: http://localhost:8000/redoc (ReDoc)
- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **SQLAlchemy Docs**: https://docs.sqlalchemy.org/

## License

This project is proprietary and confidential.

---

**Last Updated**: January 2026  

