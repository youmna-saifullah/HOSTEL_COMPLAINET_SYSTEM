"""
controllers/student_controller.py
---------------------------------
Business logic for everything a STUDENT can do.

MVC flow:
    Route (student_routes.py)  ->  Controller (this file)  ->  Model (Complaint)
The route calls these functions; this file performs the DB work and returns
data; the route then renders the matching template (View).
"""

from models import db
from models.complaint import Complaint


def add_complaint(title, description, category):
    """Create and persist a new complaint. Returns the created object."""
    complaint = Complaint(
        title=title.strip(),
        description=description.strip(),
        category=category,
        status="Pending",  # every new complaint starts as Pending
    )
    db.session.add(complaint)
    db.session.commit()
    return complaint


def get_all_complaints():
    """Return every complaint, newest first (student 'View My Complaints')."""
    return Complaint.query.order_by(Complaint.created_at.desc()).all()


def get_complaint(complaint_id):
    """Fetch a single complaint by id (used to pre-fill the edit form)."""
    return Complaint.query.get(complaint_id)


def update_complaint(complaint_id, title, description, category):
    """Edit an existing complaint's details. Returns True on success."""
    complaint = Complaint.query.get(complaint_id)
    if not complaint:
        return False
    complaint.title = title.strip()
    complaint.description = description.strip()
    complaint.category = category
    db.session.commit()
    return True


def delete_complaint(complaint_id):
    """Delete a complaint by id. Returns True if a row was removed."""
    complaint = Complaint.query.get(complaint_id)
    if not complaint:
        return False
    db.session.delete(complaint)
    db.session.commit()
    return True


def get_statistics():
    """Return counts used by the student statistics card."""
    return {
        "total": Complaint.query.count(),
        "pending": Complaint.query.filter_by(status="Pending").count(),
        "in_progress": Complaint.query.filter_by(status="In Progress").count(),
        "resolved": Complaint.query.filter_by(status="Resolved").count(),
    }
