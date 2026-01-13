from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
# Security: Use environment variable for SECRET_KEY with a fallback for local dev
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "cbc56061af1d8e61033ff15f771e479b"
)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
db = SQLAlchemy(app)

from flask_blog import routes
