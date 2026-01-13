# FastAPI Blog Starter Kit

**Description:** A comprehensive FastAPI blog implementation with user authentication, database models, and a clean, scalable architecture. This implementation provides the same functionality as the Flask version using FastAPI's modern async capabilities.

## Project Structure

```text
fastapi_blog/
├── app/
│   ├── __init__.py
│   ├── main.py             # FastAPI application entry point
│   ├── database.py         # Database configuration
│   ├── models.py           # SQLAlchemy models
│   ├── schemas.py          # Pydantic schemas for validation
│   └── routers/            # Route handlers
│       ├── __init__.py
│       ├── auth.py         # Authentication routes
│       └── blog.py         # Blog routes
├── static/                 # Static assets
│   └── css/
├── templates/              # HTML templates (Jinja2)
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Setup Instructions

### 1. Prerequisites

- Python 3.12+
- `pip`

### 2. Installation

Navigate to the fastapi_blog directory and install the dependencies:

```bash
cd fastapi_blog
pip install -r requirements.txt
```

### 3. Database Setup

Initialize the database:

```bash
python -c "from app.database import engine, Base; Base.metadata.create_all(bind=engine)"
```

### 4. Running the Application

Execute the following command to start the development server:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8002
```

The application will be available at `http://127.0.0.1:8002`.

## Features

- **User Authentication**: Secure form-based registration and login flows.
- **Database**: Integrated SQLite database with SQLAlchemy for robust data management.
- **Async Support**: Fast and efficient async request handling.
- **Validation**: Pydantic schemas for request/response validation.
- **Responsive Layout**: Clean, responsive UI with Bootstrap CSS.
- **Interactive API Docs**: Automatic Swagger UI at `/docs`.

## Security Note

The `SECRET_KEY` is defined in main.py. Always set proper security settings in production:

- Use a strong `SECRET_KEY`
- Use a production database (PostgreSQL/MySQL)
- Implement rate limiting
- Use HTTPS in production

## License

This project is a open source project and is available under the [MIT License](../LICENSE).
