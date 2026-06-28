"""
config.py
---------
Central configuration for the Flask application.

In the MVC flow this file is read once at start-up (by app.py) and supplies
the database connection string and other Flask settings. Keeping configuration
isolated here means the rest of the code never hard-codes credentials.
"""


class Config:
    # ----- MySQL connection settings (localhost / XAMPP / WAMP defaults) -----
    DB_HOST = "localhost"
    DB_USER = "root"
    DB_PASSWORD = ""          # empty password as required
    DB_NAME = "hostel_db"

    # SQLAlchemy connection URI.
    # Driver: PyMySQL  ->  mysql+pymysql://user:password@host/database
    # Note: an empty password is represented by leaving it blank before '@'.
    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
    )

    # Disable the event system we do not use (saves memory / removes warning).
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Secret key used by Flask for flash messages / sessions.
    SECRET_KEY = "hostel-complaint-secret-key"
