# Django Blog Starter Kit

**Description:** A comprehensive Django blog implementation with user authentication, database models, and a clean, scalable architecture. This implementation provides the same functionality as the Flask version using Django's built-in features.

## Project Structure

```text
django_blog/
├── blog_project/        # Django project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── blog_app/            # Main blog application
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py         # Django forms
│   ├── models.py        # Django models
│   ├── tests.py
│   ├── urls.py          # App-specific URLs
│   └── views.py         # View logic
├── static/              # Static assets
│   ├── css/
│   └── js/
├── media/               # Media files (user uploads)
├── templates/           # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── about.html
│   ├── register.html
│   └── login.html
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Setup Instructions

### 1. Prerequisites

- Python 3.12+
- `pip`

### 2. Installation

Navigate to the django_blog directory and install the dependencies:

```bash
cd django_blog
pip install -r requirements.txt
```

### 3. Database Setup

Run migrations to create the database:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Optional)

If you want to access the Django admin:

```bash
python manage.py createsuperuser
```

### 5. Running the Application

Execute the following command to start the development server:

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8001`.

## Features

- **User Authentication**: Built-in Django authentication system with custom registration and login forms.
- **Database**: Integrated SQLite database with Django ORM for robust data management.
- **Admin Interface**: Django admin panel for managing users and posts.
- **Forms**: Django forms with built-in validation.
- **Responsive Layout**: Clean, responsive UI with Bootstrap CSS.
- **CSRF Protection**: Built-in CSRF protection for security.

## Security Note

The `SECRET_KEY` is defined in settings.py. Always set proper security settings in production:
- Set `DEBUG = False`
- Use a strong `SECRET_KEY`
- Configure `ALLOWED_HOSTS`
- Use a production database (PostgreSQL/MySQL)

## License

This project is a open source project and is available under the [MIT License](../LICENSE).
