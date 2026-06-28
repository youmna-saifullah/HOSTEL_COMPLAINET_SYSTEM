"""
routes/main_routes.py
---------------------
Top-level routes (the landing page with Student / Admin cards).
"""

from flask import Blueprint, render_template

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    # View: templates/index.html  (the two role-selection cards)
    return render_template("index.html")
