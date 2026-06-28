"""
routes/student_routes.py
------------------------
URL endpoints for the Student role.

MVC flow for each request:
    Browser -> Route (here) -> Controller (student_controller) -> Model
            -> Route renders View (templates/student/*.html)
"""

from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from controllers import student_controller
from models.complaint import CATEGORIES

# All student URLs are prefixed with /student
student_bp = Blueprint("student", __name__, url_prefix="/student")


@student_bp.route("/")
def dashboard():
    """Student dashboard with statistics card."""
    stats = student_controller.get_statistics()
    return render_template("student/dashboard.html", stats=stats)


@student_bp.route("/complaints")
def my_complaints():
    """View My Complaints (table with search)."""
    complaints = student_controller.get_all_complaints()
    return render_template("student/my_complaints.html", complaints=complaints)


@student_bp.route("/add", methods=["GET", "POST"])
def add():
    """Add Complaint form (GET) and submission handler (POST)."""
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        category = request.form.get("category", "").strip()

        # Basic server-side validation.
        if not title or not description or category not in CATEGORIES:
            flash("Please fill in all fields with valid values.", "danger")
            return redirect(url_for("student.add"))

        student_controller.add_complaint(title, description, category)
        flash("Complaint submitted successfully!", "success")
        return redirect(url_for("student.my_complaints"))

    # GET: render the form with the available categories.
    return render_template("student/add_complaint.html", categories=CATEGORIES)


@student_bp.route("/edit/<int:complaint_id>", methods=["GET", "POST"])
def edit(complaint_id):
    """Edit an existing complaint: GET shows a pre-filled form, POST saves it."""
    complaint = student_controller.get_complaint(complaint_id)
    if not complaint:
        flash("Complaint not found.", "danger")
        return redirect(url_for("student.my_complaints"))

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        category = request.form.get("category", "").strip()

        # Same server-side validation as the add form.
        if not title or not description or category not in CATEGORIES:
            flash("Please fill in all fields with valid values.", "danger")
            return redirect(url_for("student.edit", complaint_id=complaint_id))

        student_controller.update_complaint(complaint_id, title, description, category)
        flash("Complaint updated successfully!", "success")
        return redirect(url_for("student.my_complaints"))

    # GET: render the form pre-filled with the current values.
    return render_template(
        "student/edit_complaint.html",
        complaint=complaint,
        categories=CATEGORIES,
    )


@student_bp.route("/delete/<int:complaint_id>", methods=["POST"])
def delete(complaint_id):
    """Delete one of the complaints."""
    if student_controller.delete_complaint(complaint_id):
        flash("Complaint deleted.", "success")
    else:
        flash("Complaint not found.", "danger")
    return redirect(url_for("student.my_complaints"))
