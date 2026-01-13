# Security Guidelines

This document outlines security practices, known limitations, and a production deployment checklist for the Multi-Framework Blog Starter Kit.

## Security Practices

### 1. Password Hashing

- **Flask**: Currently uses plain text for the demo admin account. Production should use `Flask-Bcrypt`.
- **Django**: Uses Django's built-in `PBKDF2` hashing with a SHA256 hash.
- **FastAPI**: Uses `passlib` with `bcrypt` for all users.

### 2. Secret Keys

- Each implementation uses a `SECRET_KEY` for session management and security tokens.
- **Development**: A default key is provided in the codebase.
- **Production**: **MUST** be overridden using environment variables.

### 3. CSRF Protection

- **Flask**: Handled via `Flask-WTF` (CSRF tokens are included in forms).
- **Django**: Built-in CSRF protection is active.
- **FastAPI**: Not implemented in this basic demo. Should use a library like `fastapi-csrf` for production.

### 4. SQL Injection

- All versions use ORMs (SQLAlchemy or Django ORM) which protect against SQL injection by using parameterized queries.

## Production Checklist

- [ ] Set `DEBUG = False` (Django) / Remove debug flags (Flask/FastAPI).
- [ ] Override `SECRET_KEY` with a strong, unique value in environment variables.
- [ ] Use a production-grade database (PostgreSQL, MySQL).
- [ ] Enable HTTPS/SSL.
- [ ] Configure `ALLOWED_HOSTS` (Django).
- [ ] Implement rate limiting on authentication endpoints.
- [ ] Remove all demo/hardcoded credentials.

## Reporting Vulnerabilities

If you discover a security vulnerability, please open a GitHub issue or contact the project maintainers directly.
