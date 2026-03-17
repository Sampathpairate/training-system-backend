# Training Data Management System - Backend

FastAPI-based backend for the Training Data Management System with PostgreSQL database and JWT authentication.

## Features

- User authentication with JWT tokens
- Role-based access control (Admin, Data Entry, Viewer)
- RESTful API for training data management
- CSV/Excel file upload support
- Analytics endpoints
- Data validation and error handling
- PostgreSQL database integration

## Prerequisites

- Python 3.8+
- PostgreSQL 12+
- pip or poetry

## Installation

### 1. Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

Copy `.env.example` to `.env` and update with your settings:

```bash
cp .env.example .env
```

Update the `.env` file with your PostgreSQL connection details:

```
DATABASE_URL=postgresql://username:password@localhost/training_db
SECRET_KEY=your-super-secret-key-here
```

### 4. Create PostgreSQL Database

```bash
# Using psql
psql -U postgres
CREATE DATABASE training_db;
```

Or use Docker:

```bash
docker-compose up -d
```

## Running the Application

### Development

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`
- Interactive API docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Production

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## Testing

```bash
pytest tests/ -v
```

## API Endpoints

### Authentication

- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login with credentials
- `POST /api/auth/refresh` - Refresh access token
- `POST /api/auth/logout` - Logout

### Training Data

- `GET /api/trainings` - List all trainings
- `GET /api/trainings/{id}` - Get training details
- `POST /api/trainings` - Create training
- `PUT /api/trainings/{id}` - Update training
- `DELETE /api/trainings/{id}` - Delete training

### Schools

- `GET /api/schools` - List all schools
- `GET /api/schools/{id}` - Get school details
- `POST /api/schools` - Create school
- `PUT /api/schools/{id}` - Update school

### Upload

- `POST /api/upload` - Upload CSV/Excel file
- `GET /api/upload/preview` - Preview uploaded data

### Analytics

- `GET /api/analytics/stats` - Dashboard statistics
- `GET /api/analytics/participants-by-session` - Chart data
- `GET /api/analytics/training-distribution` - Distribution data
- `GET /api/analytics/top-schools` - Top schools leaderboard

## Project Structure

```
app/
├── main.py              # FastAPI app entry point
├── config.py            # Configuration settings
├── database.py          # Database connection
├── models/              # SQLAlchemy models
├── schemas/             # Pydantic request/response schemas
├── routes/              # API endpoint handlers
├── middleware/          # Custom middleware (auth, etc)
├── services/            # Business logic
└── utils/               # Helper functions

tests/                   # Unit and integration tests
requirements.txt        # Python dependencies
.env.example            # Environment configuration template
```

## Authentication Flow

1. User registers with username, email, and password
2. Password is hashed with bcrypt and stored in database
3. User logs in with credentials
4. Server returns JWT access token (30 min expiry) and refresh token (7 days expiry)
5. Client includes access token in Authorization header for protected routes
6. Token automatically refreshed when expired using refresh token

## Database

- **Users**: Store user accounts with hashed passwords and roles
- **Schools**: Store school information
- **Training Sessions**: Store training data linked to schools
- **Deleted Records**: Audit trail for soft-deleted records

## Development

### Create New Endpoint

1. Add route in `app/routes/filename.py`
2. Add schema in `app/schemas/filename.py`
3. Import and include router in `app/main.py`

### Add Database Model

1. Create model in `app/models/__init__.py`
2. Create schema in `app/schemas/filename.py`
3. Create migration if needed with Alembic

## Troubleshooting

**Database connection error:**
- Check PostgreSQL is running
- Verify DATABASE_URL in .env is correct
- Ensure database exists

**Authentication error:**
- Verify SECRET_KEY is set in .env
- Check JWT token is included in Authorization header
- Token may have expired, use refresh endpoint

## License

MIT
