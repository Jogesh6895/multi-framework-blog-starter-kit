# Multi-Framework Blog Starter Kit

[![Python](https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.x-black?style=flat-square&logo=flask)](https://flask.palletsprojects.com/)
[![Django](https://img.shields.io/badge/Django-4.2+-092E20?style=flat-square&logo=django)](https://docs.djangoproject.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-009688?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com/)
[![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=flat-square&logo=sqlite)](https://www.sqlite.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-4.3-7952B3?style=flat-square&logo=bootstrap)](https://getbootstrap.com/)
[![Jinja2](https://img.shields.io/badge/Jinja2-Templates-B41717?style=flat-square&logo=jinja)](https://jinja.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[![Open Source](https://img.shields.io/badge/Open%20Source-%E2%9D%A4-brightgreen?style=flat-square)](#contributing)
[![Contributions Welcome](https://img.shields.io/badge/Contributions-Welcome-blueviolet?style=flat-square)](#contributing)

**Description:** A comprehensive blog application implemented in three popular Python web frameworks: Flask, Django, and FastAPI. Each implementation provides the same functionality with framework-specific best practices, perfect for comparing frameworks or learning different approaches to web development.

## Project Overview

This repository contains three complete blog implementations, each in a separate directory:

- **`flask_blog/`** - Flask implementation with Flask-SQLAlchemy, WTForms, and Jinja2 templates
- **`django_blog/`** - Django implementation with Django ORM, Django Forms, and Django templates
- **`fastapi_blog/`** - FastAPI implementation with SQLAlchemy, Pydantic schemas, and Jinja2 templates

## Project Structure

```text
multi_framework_blog_starter_kit/
├── flask_blog/          # Flask implementation
│   ├── static/         # Static assets (CSS, JS, images)
│   ├── templates/      # HTML templates (Jinja2)
│   ├── __init__.py     # Package initialization and configuration
│   ├── forms.py        # WTForms for registration and login
│   ├── models.py       # SQLAlchemy database models
│   ├── routes.py       # View routes and logic
│   ├── run.py          # Application entry point
│   └── requirements.txt # Python dependencies
│
├── django_blog/         # Django implementation
│   ├── blog_project/   # Django project settings
│   │   ├── settings.py # Django configuration
│   │   └── urls.py    # Main URL configuration
│   ├── blog_app/       # Main blog application
│   │   ├── models.py   # Django models
│   │   ├── forms.py    # Django forms
│   │   ├── views.py    # View logic
│   │   └── urls.py    # App-specific URLs
│   ├── static/         # Static assets
│   ├── templates/      # HTML templates
│   ├── manage.py       # Django management script
│   └── requirements.txt # Python dependencies
│
├── fastapi_blog/        # FastAPI implementation
│   ├── app/           # Main application package
│   │   ├── main.py    # FastAPI application
│   │   ├── database.py # Database configuration
│   │   ├── models.py  # SQLAlchemy models
│   │   ├── schemas.py # Pydantic schemas
│   │   └── routers/   # Route handlers
│   ├── static/        # Static assets
│   ├── templates/     # HTML templates (Jinja2)
│   └── requirements.txt # Python dependencies
│
├── LICENSE            # MIT License
├── AGENTS.md         # Agent reference file for AI assistance
└── README.md         # This file
```

## Common Features

All three implementations include:

- **User Authentication**: Registration and login functionality
- **Blog Posts**: Home page with sample posts
- **About Page**: Information about the blog
- **Responsive UI**: Clean, Bootstrap-based interface
- **SQLite Database**: Each framework with its own database file

## Framework-Specific Features

### Flask

- Lightweight and flexible
- Minimal boilerplate
- Jinja2 templating
- Flask-SQLAlchemy ORM
- WTForms for form validation

### Django

- Built-in admin panel
- Comprehensive ORM
- Django Forms with built-in validation
- Built-in authentication system
- Mature ecosystem

### FastAPI

- Async support for high performance
- Automatic API documentation (Swagger UI)
- Pydantic schemas for validation
- Type hints throughout
- Modern async/await syntax

## Quick Start

Choose your preferred framework and navigate to its directory for specific setup instructions:

```bash
# For Flask
cd flask_blog
pip install -r requirements.txt
python -c "from flask_blog import app, db; with app.app_context(): db.create_all()"
python run.py

# For Django
cd django_blog
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8001

# For FastAPI
cd fastapi_blog
pip install -r requirements.txt
python -c "from app.database import engine, Base; Base.metadata.create_all(bind=engine)"
uvicorn app.main:app --reload --port 8002
```

For detailed setup instructions, see the README.md in each respective directory.

## Technology Comparison

| Feature       | Flask                | Django                | FastAPI             |
| ------------- | -------------------- | --------------------- | ------------------- |
| **Routing**   | Decorator-based      | URLconf patterns      | Decorator-based     |
| **ORM**       | Flask-SQLAlchemy     | Django ORM            | SQLAlchemy          |
| **Forms**     | WTForms              | Django Forms          | Pydantic            |
| **Templates** | Jinja2               | Django Templates      | Jinja2              |
| **Async**     | Limited              | Limited               | Native              |
| **API Docs**  | Manual/Flask-RESTful | Django REST Framework | Automatic (Swagger) |
| **Admin**     | Flask-Admin          | Built-in              | Manual              |

## Future Enhancements

Planned features for all implementations:

- **User Profiles**: Custom dashboards and profile pictures
- **Post CRUD**: Full create, read, update, delete functionality
- **Comments System**: User comments on posts
- **Search Functionality**: Filter posts by title/content
- **Pagination**: Handle large volumes of posts
- **User Roles**: Admin, editor, and contributor roles

## Security Notes

- Each implementation uses a default `SECRET_KEY` for development
- **Always** use environment variables for production secrets
- Implement proper password hashing (bcrypt/argon2) in production
- Use HTTPS in production
- Implement rate limiting and CSRF protection
- See [SECURITY.md](SECURITY.md) for detailed security guidelines and production deployment checklist

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

Contributions are welcome! Feel free to submit pull requests or open issues for any framework implementation.

## Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Django Documentation](https://docs.djangoproject.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
