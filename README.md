# Flask Blog Starter Kit

**Description:** A comprehensive, modular Flask blog boilerplate for developers. This production-ready starter kit includes user authentication (Registration/Login), SQLAlchemy database models, and a clean, scalable architecture. Perfect for building and learning professional Python web applications.

## Project Structure

```text
flask_blog_starter_kit/
├── flaskblog/          # Main application package
│   ├── static/         # Static assets (CSS, JS, images)
│   ├── templates/      # HTML templates (Jinja2)
│   ├── __init__.py     # Package initialization and configuration
│   ├── forms.py        # WTForms for registration and login
│   ├── models.py       # SQLAlchemy database models
│   └── routes.py       # View routes and logic
├── run.py              # Application entry point
├── requirements.txt    # Python dependencies
├── .agent/             # Agent workflows and configurations
├── .gitignore          # Files excluded from version control
├── LICENSE             # Project license
└── README.md           # Project documentation
```

## Setup Instructions

### 1. Prerequisites

- Python 3.12+
- `pip`

### 2. Installation

Clone the repository and install the dependencies:

```bash
pip install -r requirements.txt
```

### 3. Running the Application

Execute the following command to start the development server:

```bash
python run.py
```

The application will be available at `http://127.0.0.1:5000`.

## Features

- **User Authentication**: Secure registration and login flows using Flask-WTF and WTForms.
- **Database**: Integrated SQLite database with SQLAlchemy for robust data management.
- **Modular Packaging**: Scalable directory structure following industry-standard Flask patterns.
- **Responsive Layout**: Clean, responsive UI with customized vanilla CSS.

## Future Scope

This starter kit is designed to be easily extensible. Future planned features include:

- **User Profiles**: Custom user dashboards and profile picture uploads.
- **Post Management**: Full CRUD functionality to create, update, and delete blog posts via the UI.
- **Password Hashing**: Implementation of `Flask-Bcrypt` for advanced security.
- **Search Functionality**: A search bar to filter posts by title or content.
- **Pagination**: Handle large volumes of posts with multi-page navigation.
- **API Support**: Integration of Flask-RESTful for a headless CMS experience.

## Security Note

The `SECRET_KEY` is currently loaded from an environment variable for security. For local development, a default key is used. Always set `SECRET_KEY` in your production environment.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
