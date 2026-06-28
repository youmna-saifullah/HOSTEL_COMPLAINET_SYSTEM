"""
models package
--------------
Holds the SQLAlchemy database object (`db`) and the data models (the "M" in MVC).

`db` is created here without an app so it can be imported anywhere without
causing circular imports. It is later bound to the Flask app inside app.py
via `db.init_app(app)`.
"""

from flask_sqlalchemy import SQLAlchemy

# Single shared SQLAlchemy instance used across the whole project.
db = SQLAlchemy()

# Import models so that `db.create_all()` can discover them.
from models.complaint import Complaint  # noqa: E402,F401
