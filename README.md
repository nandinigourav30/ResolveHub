# ResolveHub – Complaint & Service Management Platform

ResolveHub is a full-stack service management platform designed to simplify complaint registration, tracking, assignment, and resolution.

## Project Status

🚧 Currently under development.

## Project Objectives

- Streamline customer complaint management.
- Implement secure authentication and role-based access control.
- Manage the complete complaint lifecycle.
- Develop and test RESTful APIs.
- Maintain a normalized relational database.

## Planned Features

### Customer
- Registration and login
- Complaint submission
- Complaint tracking
- Search and filtering
- Complaint history

### Support Agent
- View assigned complaints
- Update complaint status
- Provide resolution notes

### Administrator
- Manage users and categories
- Assign complaints to support agents
- Manage complaint priorities
- Monitor complaint progress

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Database | MySQL |
| ORM | SQLAlchemy |
| Authentication | JWT |
| API Testing | Postman |
| Automated Testing | Pytest |
| Version Control | Git, GitHub |

## Project Structure

- `backend/` – Backend application and REST APIs
- `frontend/` – User interface
- `tests/` – Manual and automated testing
- `docs/` – Project documentation



## Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Application health check |
| GET | `/health/db` | Database health check |

## Running the Backend

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the FastAPI server:

```bash
python -m uvicorn backend.main:app
```

API documentation is available at:

http://127.0.0.1:8000/docs

## Database Integration

- MySQL 8.0 database
- SQLAlchemy ORM
- PyMySQL database driver
- Environment-based database configuration
- Database connection pooling
- Database health-check API

### Database Setup

1. Create a MySQL database named `resolvehub`.
2. Copy `.env.example` to `.env`.
3. Configure your MySQL credentials.
4. Start the FastAPI server.

### Database Health Check

`GET /health/db`

Verifies connectivity between the FastAPI backend and MySQL database.

### Windows Compatibility

If Windows Application Control blocks SQLAlchemy's compiled extensions, install SQLAlchemy without its optional Cython extensions:

```powershell
python -m pip uninstall sqlalchemy -y
$env:DISABLE_SQLALCHEMY_CEXT = "1"
python -m pip install --no-cache-dir --no-binary=sqlalchemy sqlalchemy==2.1.10
```

## Author

Nandini Gourav
