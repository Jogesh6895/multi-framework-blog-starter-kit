---
description: how to maintain and extend the Flask application
---

# Maintenance Guide for Flask Blog Application

This guide outlines how to perform common maintenance and extension tasks on the modularized Flask application.

## 1. Adding a New Route

To add a new page or endpoint:

1. Open `flaskblog/routes.py`.
2. Define the route using the `@app.route()` decorator.
3. If the route requires a template, add the HTML file to `flaskblog/templates/`.
4. If the route handles a form, define the form in `flaskblog/forms.py` and import it in `flaskblog/routes.py`.

## 2. Adding a New Database Model

To add a new table to the database:

1. Open `flaskblog/models.py`.
2. Define the new model class inheriting from `db.Model`.
3. established relationships if necessary (e.g., `db.relationship`).
4. To apply changes to the SQLite database (`site.db`), you may need to recreate the database or use a migration tool like Flask-Migrate.

## 3. Configuration and Security

- **Secret Key**: Managed in `flaskblog/__init__.py`. Ensure `SECRET_KEY` environment variable is set in production.
- **Database URI**: Configured in `flaskblog/__init__.py`.

## 4. Troubleshooting

- **Missing SQLite**: If you encounter `ModuleNotFoundError: No module named '_sqlite3'`, ensure you are using a Python version that includes the SQLite standard library (e.g., Python 3.12).
- **Environment Management**: Always use a virtual environment and keep `requirements.txt` updated.

## 5. License

This project is licensed under the MIT License. See the [LICENSE](file:///home/jogesh/Desktop/Projects/git_projects/flask_blog_starter_kit/LICENSE) file in the root directory for full details.
