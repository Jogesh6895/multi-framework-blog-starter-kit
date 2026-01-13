# Agent Reference File

## Project Overview

This is a multi-framework blog starter kit project implementing the same blog functionality in three different Python web frameworks: Flask, Django, and FastAPI.

## Project Structure

```
multi_framework_blog_starter_kit/
├── flask_blog/          # Flask implementation
├── django_blog/         # Django implementation
├── fastapi_blog/        # FastAPI implementation
├── LICENSE
├── README.md
└── AGENTS.md           # This file
```

## Common Functionality Across All Frameworks

Each framework implementation provides:

1. **User Authentication**: Registration and login pages
2. **Blog Home**: Display sample blog posts
3. **About Page**: Static information page
4. **Responsive UI**: Bootstrap-based templates
5. **SQLite Database**: Each with its own database file

## Framework-Specific Implementation Details

### Flask Implementation (`flask_blog/`)

**Key Files:**

- `__init__.py` - App initialization, Flask config, SQLAlchemy setup
- `routes.py` - Route handlers (home, about, register, login)
- `models.py` - SQLAlchemy models (User, Post)
- `forms.py` - WTForms (RegistrationForm, LoginForm)
- `templates/` - Jinja2 HTML templates
- `static/` - CSS, JS files

**Key Dependencies:**

- flask
- flask-sqlalchemy
- flask-wtf
- email-validator

**Running:**

```bash
cd flask_blog
pip install -r requirements.txt
python -c "from flask_blog import app, db; with app.app_context(): db.create_all()"
python run.py
# Access at http://127.0.0.1:5000
```

**Database:** SQLite (`site.db`)

**Important Notes:**

- Package name is `flask_blog` (not `flaskblog`)
- Uses Flask's flash messaging for notifications
- Jinja2 template syntax: `{{ variable }}`, `{% block %}`

### Django Implementation (`django_blog/`)

**Key Files:**

- `blog_project/settings.py` - Django project settings
- `blog_project/urls.py` - Main URL configuration
- `blog_app/models.py` - Django ORM models
- `blog_app/forms.py` - Django forms
- `blog_app/views.py` - View functions
- `blog_app/urls.py` - App-specific URL routing
- `manage.py` - Django management script
- `templates/` - Django HTML templates
- `static/` - Static assets

**Key Dependencies:**

- Django>=4.2,<5.0

**Running:**

```bash
cd django_blog
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
# Access at http://127.0.0.1:8001
```

**Database:** SQLite (`db.sqlite3`)

**Important Notes:**

- Uses built-in Django User model for authentication
- Django messages framework for notifications
- Django template syntax: `{{ variable }}`, `{% block %}`, `{% csrf_token %}`
- Built-in admin panel at `/admin/`
- Settings include: `blog_app` in INSTALLED_APPS, templates directory configured

### FastAPI Implementation (`fastapi_blog/`)

**Key Files:**

- `app/main.py` - FastAPI application entry point
- `app/database.py` - SQLAlchemy database setup
- `app/models.py` - SQLAlchemy models
- `app/schemas.py` - Pydantic schemas for validation
- `app/routers/auth.py` - Authentication routes
- `app/routers/blog.py` - Blog routes
- `templates/` - Jinja2 HTML templates
- `static/` - Static assets

**Key Dependencies:**

- fastapi>=0.104.0,<0.115.0
- uvicorn[standard]>=0.24.0,<0.31.0
- sqlalchemy>=2.0.0,<2.1.0
- passlib[bcrypt]>=1.7.4,<1.8.0
- python-multipart>=0.0.6,<0.0.10
- jinja2>=3.1.2,<3.2.0
- email-validator>=2.0.0,<3.0.0

**Running:**

```bash
cd fastapi_blog
pip install -r requirements.txt
# Initialize database
python -c "from app.database import engine, Base; Base.metadata.create_all(bind=engine)"
# Run server
uvicorn app.main:app --reload --host 127.0.0.1 --port 8002
# Access at http://127.0.0.1:8002
# API docs at http://127.0.0.1:8002/docs
```

**Database:** SQLite (`blog.db`)

**Important Notes:**

- Async/await syntax for route handlers
- Pydantic for request/response validation
- Automatic Swagger UI at `/docs`
- Jinja2Templates for HTML rendering
- Bcrypt password hashing via passlib
- OAuth2-style password hashing with Form support (simplified for demo)

## Database Models

All frameworks implement similar models:

### User Model

- `id`: Primary key
- `username`: Unique string (max 20 chars)
- `email`: Unique email address
- `image_file`: Profile image filename (default: 'default.jpg')
- `password`: Hashed password
- `posts`: Relationship to Post model

### Post Model

- `id`: Primary key
- `title`: Post title (max 100 chars)
- `content`: Post content (text)
- `date_posted`: Timestamp
- `user_id`: Foreign key to User
- `author`: Relationship to User model

## Routes/URL Patterns

### Common Routes

- `/` or `/home/` - Home page with posts
- `/about/` - About page
- `/register/` - User registration (GET/POST) -> Redirects to Login
- `/login/` - User login (GET/POST)
- `/logout/` - User logout (where implemented)

### Framework-Specific Routes

**Flask:**

- Uses `@app.route()` decorators
- Uses `url_for()` for URL generation

**Django:**

- Uses `path()` in `urls.py`
- Uses `{% url 'viewname' %}` in templates

**FastAPI:**

- Uses `@router.get()`, `@router.post()` decorators
- Hardcoded URLs in templates for simplicity

## Template Structure

All frameworks use Bootstrap 4 for styling with custom CSS.

### Base Template Features

- Navbar with navigation
- Flash messages/alerts area
- Content block for page-specific content
- Sidebar with placeholder content
- Bootstrap JS and CSS

### Page Templates

- `base.html` - Base layout template
- `home.html` - Post listing
- `about.html` - About page
- `register.html` - Registration form
- `login.html` - Login form

## CSS Styling

- Uses Bootstrap 4.3.1
- Custom styles in `static/css/main.css` (same file copied to all frameworks)
- Responsive design with mobile support
- Navigation bar styling
- Content section styling
- Form styling

## Authentication Methods

**Flask:**

- Manual session management
- Login stores user in session
- Uses Flask-Login concept (simplified)

**Django:**

- Built-in Django auth system
- `authenticate()`, `login()`, `logout()` functions
- User objects stored in request

**FastAPI:**

- Form-based authentication (simplified for HTML templates)
- Bcrypt password hashing
- No session management in demo (would use JWT tokens in full implementation)

## Development Notes

### Flask

- Lightweight, minimal boilerplate
- Easy to customize
- Requires more setup for features built-in to Django

### Django

- "Batteries included" framework
- Built-in admin panel
- More structured but requires following Django conventions
- Automatic CSRF protection

### FastAPI

- Modern async support
- Type hints required
- Automatic API documentation
- Better performance for I/O operations
- Requires more boilerplate for HTML rendering vs APIs

## Common Tasks

### Adding a New Page

1. **Flask:** Add route in `routes.py`, create template in `templates/`
2. **Django:** Add view in `views.py`, add URL pattern in `urls.py`, create template
3. **FastAPI:** Add route handler in appropriate router file, create template

### Modifying Database Models

1. **Flask:** Modify `models.py`, delete `site.db`, restart app
2. **Django:** Modify models, run `makemigrations` and `migrate`
3. **FastAPI:** Modify `models.py`, delete `blog.db`, recreate database

### Adding Form Validation

1. **Flask:** Add validators in WTForms (`forms.py`)
2. **Django:** Add validators in Django forms (`forms.py`)
3. **FastAPI:** Add constraints in Pydantic schemas (`schemas.py`)

## Testing

### Flask

```bash
cd flask_blog
# Test: python -m pytest
```

### Django

```bash
cd django_blog
# Test: python manage.py test
```

### FastAPI

```bash
cd fastapi_blog
# Test: python -m pytest
```

## Deployment Considerations

### Common for All:

- Set `DEBUG = False` (Django) or remove debug mode
- Use strong `SECRET_KEY` from environment variables
- Use production database (PostgreSQL, MySQL)
- Configure static files serving
- Implement proper logging

### Framework-Specific:

- **Flask:** Use Gunicorn or uWSGI with Nginx
- **Django:** Configure `ALLOWED_HOSTS`, use WhiteNoise for static files
- **FastAPI:** Use Uvicorn with Gunicorn workers

## Security Best Practices

1. **Environment Variables:** Store secrets (SECRET_KEY, DB credentials) in `.env` files
2. **Password Hashing:** Always use bcrypt or argon2
3. **HTTPS:** Use SSL/TLS in production
4. **CSRF Protection:** Implement CSRF tokens for forms
5. **Input Validation:** Validate all user inputs
6. **SQL Injection:** Use ORM parameterized queries (all frameworks do this by default)
7. **Rate Limiting:** Implement rate limiting for authentication endpoints
8. **Session Security:** Use secure, HTTP-only cookies

## Troubleshooting

### Common Issues

**Import Errors:**

- Flask: Ensure package name is `flask_blog` not `flaskblog`
- Django: Ensure `blog_app` is in INSTALLED_APPS
- FastAPI: Check `PYTHONPATH` includes project root

**Database Errors:**

- Delete database file and restart app
- Run migrations (Django)
- Check file permissions

**Template Not Found:**

- Check `TEMPLATES` setting (Django)
- Verify template directory path (Flask/FastAPI)
- Ensure `{% load static %}` or `{% static %}` is used

## Future Enhancement Ideas

1. Add user profiles with profile pictures
2. Implement full CRUD for blog posts
3. Add comments system
4. Implement search functionality
5. Add pagination for posts
6. Create user roles (admin, editor, contributor)
7. Add email verification for registration
8. Implement password reset functionality
9. Add social login (OAuth)
10. Create REST API endpoints alongside HTML templates

## Contact & Resources

- Flask: https://flask.palletsprojects.com/
- Django: https://docs.djangoproject.com/
- FastAPI: https://fastapi.tiangolo.com/

## Version Information

- Flask: 2.x
- Django: 4.2.x
- FastAPI: 0.104.x
- Python: 3.9+
