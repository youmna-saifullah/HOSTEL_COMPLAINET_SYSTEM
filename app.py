"""
app.py
------
Application entry point. This file wires the whole MVC application together:

    Config (config.py)
        -> Flask app
        -> Model layer  (db, Complaint)
        -> Routes       (main / student / admin Blueprints)
        -> Views        (templates rendered by the routes)

Run with:  python app.py
"""

import pymysql
from flask import Flask

from config import Config
from models import db


def ensure_database_exists():
    """
    SQLAlchemy's create_all() builds TABLES but not the DATABASE itself.
    This helper connects to MySQL (without selecting a database) and creates
    `hostel_db` if it does not already exist, so the app works on first run.
    """
    connection = pymysql.connect(
        host=Config.DB_HOST,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
    )
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                f"CREATE DATABASE IF NOT EXISTS {Config.DB_NAME} "
                "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
            )
        connection.commit()
    finally:
        connection.close()


def create_app():
    """Application factory: builds and configures the Flask app."""
    app = Flask(__name__)
    app.config.from_object(Config)

    # --- Bind the Model layer to this app ---
    db.init_app(app)

    # --- Register the Routes (Controllers are called inside them) ---
    from routes.main_routes import main_bp
    from routes.student_routes import student_bp
    from routes.admin_routes import admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(student_bp)
    app.register_blueprint(admin_bp)

    # --- Auto-create database + tables on first run ---
    ensure_database_exists()
    with app.app_context():
        db.create_all()  # creates the `complaint` table if missing

    return app


# Create the app at import time so `flask run` also works.
app = create_app()


if __name__ == "__main__":
    # debug=True gives auto-reload and helpful error pages during development.
    app.run(host="127.0.0.1", port=5000, debug=True)
