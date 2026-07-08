# FastAPI Foundation

A production-ready FastAPI boilerplate with authentication, role-based access control, database migrations, comprehensive logging, and middleware.

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Tested with pytest](https://img.shields.io/badge/tested%20with-pytest-blue.svg)](https://github.com/pytest-dev/pytest)

> 🚀 **Production-ready FastAPI boilerplate** for building modern REST APIs with authentication, logging, and best practices built-in.

## ⭐ Star this repo if you find it useful!

## 🚀 Quick Start

### Option 1: Traditional Setup
```bash
# 1. Clone the repository
git clone https://github.com/your-username/fastapi-foundation.git
cd fastapi-foundation

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
copy .env.example .env
# Edit .env with your database settings

# 5. Run migrations
alembic upgrade head

# 6. Start the server
python main.py
```

### Option 2: Docker Setup (Recommended)
```bash
# 1. Clone the repository
git clone https://github.com/your-username/fastapi-foundation.git
cd fastapi-foundation

# 2. Start with Docker (includes database)
docker-compose up --build

# That's it! Everything is ready to use.
```

**🎉 Your API is now running at http://localhost:8000**

- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Core Features
- ✅ **FastAPI** - Modern, fast web framework
- ✅ **SQLAlchemy 2.0** - Powerful ORM with async support
- ✅ **Alembic** - Database migrations
- ✅ **Pydantic V2** - Data validation
- ✅ **PostgreSQL** - Production database
- ✅ **Docker** - Containerized deployment ready

### Authentication & Authorization
- ✅ **Role-Based Access Control (RBAC)** - Users and roles management
- ✅ **Password Hashing** - Bcrypt encryption
- ✅ **Login System** - Email/password authentication
- 🔜 **JWT Tokens** - Ready for JWT implementation (see [JWT Guide](#jwt-implementation))

### Middleware & Logging
- ✅ **Request Context Middleware** - Request ID tracking and logging
- ✅ **CORS Middleware** - Configurable cross-origin support
- ✅ **Structured JSON Logging** - Production-ready logging with request tracking
- ✅ **CloudWatch Integration** - Optional AWS CloudWatch support

### API Features
- ✅ **RESTful API Design** - Standard HTTP methods
- ✅ **Automatic API Documentation** - Swagger UI and ReDoc
- ✅ **Pagination** - Built-in pagination support
- ✅ **Search & Filtering** - Search and filter capabilities
- ✅ **Soft Delete** - Data retention with soft delete

### DevOps & Deployment
- ✅ **Docker Support** - Full containerization with Docker Compose
- ✅ **CI/CD Pipeline** - GitHub Actions with automated deployments
- ✅ **Multi-Environment** - Development, Test/QA, Production setups
- ✅ **Health Checks** - Application health monitoring
- ✅ **Security Scanning** - Automated vulnerability detection

### Developer Experience
- ✅ **Hot Reload** - Auto-reload on code changes
- ✅ **Environment Configuration** - `.env` file support
- ✅ **Comprehensive Testing** - Test suite included
- ✅ **Type Hints** - Full type annotation support
- ✅ **Code Quality Tools** - Linting, formatting, security checks

---

## 📋 Prerequisites

- **Python 3.11+**
- **PostgreSQL 12+**
- **pip** (Python package manager)

---

## 🛠️ Quick Start

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd Foundation
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
# Copy example env file
copy .env.example .env  # Windows
# or
cp .env.example .env    # Linux/Mac

# Edit .env with your settings
# Required: DATABASE_URL
```

### 5. Run Database Migrations
```bash
alembic upgrade head
```

### 6. Start the Server
```bash
python main.py
```

The API will be available at:
- **API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🌳 Branching Strategy & Deployment

### Branch Structure
```
main (production) ← qa (test) ← develop (development)
```

| Branch | Environment | Purpose | Auto-Deploy |
|--------|-------------|---------|-------------|
| `develop` | Development | Feature integration, active development | ✅ |
| `qa` | Test/QA | Quality assurance, integration testing | ✅ |
| `main` | Production | Stable, production-ready releases | ✅ |

### Quick Deployment
```bash
# Deploy to development
git push origin develop

# Deploy to test/QA  
git push origin qa

# Deploy to production
git push origin main
```

**📚 Full deployment guide**: [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)

---

## 🐳 Docker Support

### Development with Docker

**Prerequisites:**
- Docker Desktop installed
- Docker Compose included with Docker Desktop

### Option 1: Quick Start with Docker Compose (Recommended)

**Start everything with one command:**
```bash
# Clone the repository (if not already done)
git clone https://github.com/your-username/fastapi-foundation.git
cd fastapi-foundation

# Start all services (API + PostgreSQL + Redis)
docker-compose up --build

# Or run in background
docker-compose up --build -d
```

**What this gives you:**
- ✅ FastAPI API at `http://localhost:8000`
- ✅ PostgreSQL database at `localhost:5432`
- ✅ Redis cache at `localhost:6379`
- ✅ Automatic code reloading for development
- ✅ Database migrations applied automatically

**Stop services:**
```bash
docker-compose down

# Stop and remove volumes (reset database)
docker-compose down -v
```

### Option 2: Manual Docker Build & Run

**Build the Docker image:**
```bash
# Build the image
docker build -t fastapi-foundation .

# Check image was created
docker images | grep fastapi-foundation
```

**Run the container:**
```bash
# Run with environment variables
docker run -d \
  --name fastapi-foundation \
  -p 8000:8000 \
  -e DATABASE_URL=postgresql+psycopg2://user:pass@host:5432/db \
  -e DEBUG=True \
  -e LOG_LEVEL=INFO \
  fastapi-foundation

# Check if running
docker ps
```

**View logs:**
```bash
docker logs fastapi-foundation

# Follow logs in real-time
docker logs -f fastapi-foundation
```

**Stop and remove:**
```bash
docker stop fastapi-foundation
docker rm fastapi-foundation
```

### Production Deployment with Docker

**For production environments:**
```bash
# Use production Docker Compose
docker-compose -f docker-compose.prod.yml up --build -d

# Or build production image
docker build -f Dockerfile --target production -t fastapi-foundation:prod .
```

**Production features:**
- ✅ Multi-worker Gunicorn server
- ✅ Non-root user for security
- ✅ Health checks enabled
- ✅ Optimized image size
- ✅ Security scanning ready

### Docker Configuration Files

| File | Purpose |
|------|---------|
| `Dockerfile` | Main application container definition |
| `docker-compose.yml` | Development environment (API + DB + Redis) |
| `docker-compose.prod.yml` | Production environment setup |
| `.dockerignore` | Files excluded from Docker build |

### Environment Variables for Docker

**Development (.env):**
```env
DATABASE_URL=postgresql+psycopg2://postgres:postgres@db:5432/foundation_db
REDIS_URL=redis://redis:6379
DEBUG=True
LOG_LEVEL=DEBUG
```

**Production:**
```env
DATABASE_URL=postgresql+psycopg2://prod_user:${DB_PASSWORD}@prod-db:5432/foundation_prod
REDIS_URL=redis://prod-redis:6379
DEBUG=False
LOG_LEVEL=WARNING
SECRET_KEY=${SECRET_KEY}
```

### Docker Health Checks

**Check application health:**
```bash
# View health status
docker ps

# Manual health check
docker exec fastapi-foundation curl -f http://localhost:8000/ || echo "Health check failed"
```

### Docker Volumes & Data Persistence

**Database data:**
```bash
# View volumes
docker volume ls

# Backup database
docker exec postgres_container pg_dump -U postgres foundation_db > backup.sql

# Restore database
docker exec -i postgres_container psql -U postgres foundation_db < backup.sql
```

### Troubleshooting Docker Issues

**Common issues and solutions:**

1. **Port already in use:**
   ```bash
   # Find what's using port 8000
   netstat -ano | findstr :8000  # Windows
   lsof -i :8000                 # Linux/Mac
   
   # Use different port
   docker run -p 8001:8000 fastapi-foundation
   ```

2. **Database connection failed:**
   ```bash
   # Check if database container is running
   docker ps | grep postgres
   
   # View database logs
   docker logs fastapi_foundation_db
   
   # Test database connection
   docker exec -it fastapi_foundation_db psql -U postgres -d foundation_db
   ```

3. **Image build fails:**
   ```bash
   # Build with no cache
   docker build --no-cache -t fastapi-foundation .
   
   # Build with verbose output
   docker build --progress=plain -t fastapi-foundation .
   ```

4. **Container won't start:**
   ```bash
   # Check container logs
   docker logs fastapi-foundation
   
   # Run interactively for debugging
   docker run -it fastapi-foundation /bin/bash
   ```

### Advanced Docker Usage

**Multi-stage builds:**
```dockerfile
# Development stage
FROM python:3.11-slim as development
# ... development setup

# Production stage  
FROM python:3.11-slim as production
# ... production optimizations
```

**Docker Compose overrides:**
```bash
# Use override file for local customization
# docker-compose.override.yml
version: '3.8'
services:
  web:
    volumes:
      - .:/app  # Mount local code for development
```

**Container orchestration:**
```bash
# Scale the application
docker-compose up --scale web=3

# View scaled containers
docker-compose ps
```

```
Foundation/
├── alembic/                    # Database migrations
│   └── versions/               # Migration files
├── app/
│   ├── core/                   # Core functionality
│   │   ├── config.py          # Configuration management
│   │   ├── database.py        # Database connection
│   │   ├── deps.py            # Dependency injection
│   │   └── security.py        # Password hashing
│   ├── middleware/            # Custom middleware
│   │   ├── request_context.py # Request tracking
│   │   └── README.md          # Middleware docs
│   ├── models/                # SQLAlchemy models
│   │   ├── role.py
│   │   └── user.py
│   ├── routers/               # API routes
│   │   └── v1/
│   │       └── endpoints/
│   │           ├── role.py
│   │           └── user.py
│   ├── schemas/               # Pydantic schemas
│   │   ├── role.py
│   │   └── user.py
│   ├── services/              # Business logic
│   │   ├── role.py
│   │   └── user.py
│   └── utils/                 # Utility functions
│       ├── constant.py        # Constants
│       ├── context.py         # Request context
│       ├── logger.py          # Logging setup
│       └── response.py        # Response formatting
├── tests/                     # Test suite
│   ├── test_login.py
│   └── README_LOGIN_TESTS.md
├── .env.example               # Example environment variables
├── .gitignore                 # Git ignore rules
├── alembic.ini                # Alembic configuration
├── main.py                    # Application entry point
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

---

## ⚙️ Configuration

### Environment Variables (.env)

```env
# Application
APP_NAME=Foundation
APP_VERSION=1.0.0
DEBUG=True
API_PREFIX=/api
ENVIRONMENT=local
LOG_LEVEL=INFO

# Database
DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/database_name

# CORS (JSON array string)
CORS_ORIGINS=["http://localhost:3000","http://localhost:8080"]

# Optional: AWS CloudWatch (for production)
# AWS_ACCESS_KEY_ID=your_access_key
# AWS_SECRET_ACCESS_KEY=your_secret_key
# AWS_REGION=us-east-1
```

### Database Connection

Update `DATABASE_URL` in `.env`:
```
postgresql+psycopg2://USER:PASSWORD@HOST:PORT/DATABASE
```

Example:
```
postgresql+psycopg2://postgres:postgres@localhost:5432/foundation_db
```

---

## 🔐 Authentication

### Current Implementation

The boilerplate includes:
- ✅ User registration (create user endpoint)
- ✅ User login with password verification
- ✅ Role-based user management
- ✅ Password hashing with bcrypt

### Login Example

```bash
# Create a role first
curl -X POST "http://localhost:8000/api/roles/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Admin",
    "description": "Administrator role"
  }'

# Create a user
curl -X POST "http://localhost:8000/api/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "SecurePassword123!",
    "role_id": "your-role-uuid"
  }'

# Login
curl -X POST "http://localhost:8000/api/users/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "SecurePassword123!"
  }'
```

### JWT Implementation

This boilerplate is **JWT-ready**. To add JWT authentication:

1. Add JWT settings to `.env`:
```env
SECRET_KEY=your-secret-key-here
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
```

2. Install JWT library:
```bash
pip install python-jose[cryptography]
```

3. Create JWT utilities in `app/core/security.py`:
```python
from jose import jwt
from datetime import datetime, timedelta

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=30)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm="HS256")
```

4. Add JWT middleware using the template in `app/core/deps.py`

5. Update login endpoint to return tokens

---

## 📡 API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/users/login` | Login with email/password |

### Users
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/users/` | Create new user |
| GET | `/api/users/{id}` | Get user by ID |
| PUT | `/api/users/{id}` | Update user |
| DELETE | `/api/users/{id}` | Soft delete user |
| POST | `/api/users/list` | List users (with pagination) |

### Roles
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/roles/` | Create new role |
| GET | `/api/roles/{id}` | Get role by ID |
| PUT | `/api/roles/{id}` | Update role |
| DELETE | `/api/roles/{id}` | Soft delete role |
| POST | `/api/roles/list` | List roles (with pagination) |

### Documentation
| Endpoint | Description |
|----------|-------------|
| `/docs` | Swagger UI (interactive API docs) |
| `/redoc` | ReDoc (alternative API docs) |
| `/openapi.json` | OpenAPI schema |

---

## 🧪 Testing

### Run Tests

```bash
# Automated test suite
python tests/test_login.py

# PowerShell test (Windows)
powershell -ExecutionPolicy Bypass -File tests/manual_login_test.ps1

# With pytest (if installed)
pytest tests/ -v
```

### Verify Setup

```bash
python check_setup.py
```

This checks:
- ✅ All dependencies installed
- ✅ Database connection working
- ✅ Environment variables set
- ✅ Application imports correctly

---

## 🗄️ Database

### Migrations

```bash
# Create a new migration (auto-generate from model changes)
alembic revision --autogenerate -m "Description of changes"

# Create an empty migration file (manual changes)
alembic revision -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback last migration
alembic downgrade -1

# View migration history
alembic history

# View current version
alembic current

# Rollback to specific revision
alembic downgrade <revision_id>

# Upgrade to specific revision
alembic upgrade <revision_id>
```

### Database Models

#### User Model
```python
- id: UUID (primary key)
- name: String
- email: String (unique, indexed)
- hashed_password: String
- role_id: UUID (foreign key)
- is_active: Boolean
- is_deleted: Boolean (soft delete)
- created_at: DateTime
- updated_at: DateTime
```

#### Role Model
```python
- id: UUID (primary key)
- name: String (unique)
- description: String
- is_active: Boolean
- is_deleted: Boolean (soft delete)
- created_at: DateTime
- updated_at: DateTime
```

---

## 🔍 Logging

### Structured Logging

All requests are logged with:
- Request ID (UUID)
- Method and path
- Client IP
- Response status
- Request duration (ms)

Example log:
```json
{
  "timestamp": "2024-01-01T12:00:00.123456",
  "level": "INFO",
  "request_id": "550e8400-e29b-41d4-a716-446655440000",
  "service": "Foundation",
  "environment": "local",
  "message": "Incoming request: POST /api/users/login",
  "method": "POST",
  "path": "/api/users/login",
  "client_ip": "127.0.0.1",
  "duration_ms": 123.45
}
```

### Request Tracking

Every request gets a unique ID that can be:
- Tracked across logs
- Returned in response headers (`X-Request-ID`)
- Used for debugging

---

## 🚢 Deployment

### Production Checklist

- [ ] Change `DEBUG=False` in `.env`
- [ ] Set secure `SECRET_KEY`
- [ ] Configure production database
- [ ] Set specific CORS origins (not `["*"]`)
- [ ] Use HTTPS
- [ ] Set up proper logging (CloudWatch/ELK)
- [ ] Configure health check endpoints
- [ ] Set up monitoring and alerts
- [ ] Run database migrations
- [ ] Use production ASGI server (Gunicorn)

### Docker (Coming Soon)

```dockerfile
# Dockerfile example
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Production Server

```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

---

## 🎨 Customization

### Adding New Endpoints

1. **Create Model** in `app/models/`
2. **Create Schema** in `app/schemas/`
3. **Create Service** in `app/services/`
4. **Create Router** in `app/routers/v1/endpoints/`
5. **Create Migration**: `alembic revision --autogenerate -m "Add new model"`
6. **Apply Migration**: `alembic upgrade head`

### Adding Middleware

Create middleware in `app/middleware/` and register in `main.py`:

```python
from app.middleware.your_middleware import YourMiddleware

app.add_middleware(YourMiddleware)
```

### Custom Response Format

Modify `app/utils/response.py` to change API response structure.

---

## 🤝 Contributing

This is a boilerplate template. Feel free to:
- Fork and modify for your needs
- Add features you need
- Share improvements

### Code Style

- Follow PEP 8
- Use type hints
- Write docstrings
- Keep functions focused and small

---

## 📚 Documentation

- [Testing Guide](tests/README_LOGIN_TESTS.md) - How to test the application
- [Middleware Guide](app/middleware/README.md) - Middleware documentation
- [Quick Start Guide](QUICK_START_LOGIN_TEST.md) - 5-minute quick start
- [Dependency Fix](DEPENDENCY_FIX.md) - Troubleshooting dependencies

---

## 🛡️ Security

### Best Practices

- ✅ Passwords are hashed with bcrypt
- ✅ SQL injection protection via ORM
- ✅ CORS properly configured
- ✅ Environment variables for secrets
- ⚠️ **TODO**: Add rate limiting
- ⚠️ **TODO**: Implement JWT authentication
- ⚠️ **TODO**: Add input validation

### Security Considerations

- Never commit `.env` file
- Rotate secrets regularly
- Use HTTPS in production
- Implement rate limiting for login
- Add request validation
- Enable security headers

---

## 📝 License

This is a boilerplate template - use it however you want!

---

## 🐛 Known Issues & Limitations

This is a **boilerplate/starter template**, not a production-ready application. Known limitations:

- 🔜 JWT authentication not implemented (ready for implementation)
- 🔜 No rate limiting
- 🔜 No email verification
- 🔜 No password reset functionality
- 🔜 Limited test coverage
- 🔜 No Docker configuration
- 🔜 No CI/CD pipeline

These are intentionally left for you to implement based on your specific needs.

---

## 🆘 Troubleshooting

### Database Connection Error
```bash
# Check PostgreSQL is running
# Verify DATABASE_URL in .env
# Test connection
python -c "from app.core.database import engine; print(engine.url)"
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt

# Verify setup
python check_setup.py
```

### Migration Errors
```bash
# Check current migration state
alembic current

# View migration history
alembic history

# Reset database (WARNING: deletes all data)
alembic downgrade base
alembic upgrade head
```

### Port Already in Use
```bash
# Change port in main.py
uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True)
```

---

## 📞 Support

For issues and questions:
1. Check [documentation](#-documentation)
2. Review [troubleshooting](#-troubleshooting)
3. Check existing issues/discussions

---

## ✨ What's Next?

After setting up this boilerplate, consider adding:

1. **JWT Authentication** - Full token-based auth
2. **Email Service** - Email verification and password reset
3. **File Upload** - Profile pictures, documents
4. **Caching** - Redis integration
5. **Background Tasks** - Celery/RQ for async tasks
6. **API Versioning** - Better version management
7. **Rate Limiting** - Request throttling
8. **Webhooks** - Event notifications
9. **Admin Panel** - Web-based administration
10. **Documentation** - More detailed API docs

---

**Happy Coding! 🚀**

Built with ❤️ using FastAPI
