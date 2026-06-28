"""
routes/admin_routes.py
----------------------
URL endpoints for the Admin role.

MVC flow for each request:
    Browser -> Route (here) -> Controller (admin_controller) -> Model
            -> Route renders View (templates/admin/*.html)
"""

from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from controllers import admin_controller
from models.complaint import STATUSES

# All admin URLs are prefixed with /admin
admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/")
def dashboard():
    """
    Admin dashboard: statistics cards + all complaints table with
    'Filter by Status' (read from the ?status= query string).
    """
    status_filter = request.args.get("status", "")
    complaints = admin_controller.get_complaints(status_filter)
    stats = admin_controller.get_statistics()
    return render_template(
        "admin/dashboard.html",
        complaints=complaints,
        stats=stats,
        statuses=STATUSES,
        active_filter=status_filter,
    )


@admin_bp.route("/update/<int:complaint_id>", methods=["POST"])
def update(complaint_id):
    """Update Complaint Status."""
    new_status = request.form.get("status", "")
    if admin_controller.update_status(complaint_id, new_status):
        flash("Status updated.", "success")
    else:
        flash("Could not update status.", "danger")
    return redirect(url_for("admin.dashboard"))


@admin_bp.route("/delete/<int:complaint_id>", methods=["POST"])
def delete(complaint_id):
    """Delete any complaint."""
    if admin_controller.delete_complaint(complaint_id):
        flash("Complaint deleted.", "success")
    else:
        flash("Complaint not found.", "danger")
    return redirect(url_for("admin.dashboard"))
