"""
controllers/admin_controller.py
-------------------------------
Business logic for everything an ADMIN can do.

MVC flow:
    Route (admin_routes.py)  ->  Controller (this file)  ->  Model (Complaint)
The admin can view all complaints, filter by status, update status and delete.
"""

from models import db
from models.complaint import Complaint, STATUSES


def get_complaints(status_filter=None):
    """
    Return complaints, optionally filtered by status.
    Used for 'View All Complaints' and 'Filter by Status'.
    """
    query = Complaint.query
    if status_filter and status_filter in STATUSES:
        query = query.filter_by(status=status_filter)
    return query.order_by(Complaint.created_at.desc()).all()


def update_status(complaint_id, new_status):
    """Update a complaint's status. Returns True on success."""
    if new_status not in STATUSES:
        return False
    complaint = Complaint.query.get(complaint_id)
    if not complaint:
        return False
    complaint.status = new_status
    db.session.commit()
    return True


def delete_complaint(complaint_id):
    """Delete any complaint (admin privilege). Returns True if removed."""
    complaint = Complaint.query.get(complaint_id)
    if not complaint:
        return False
    db.session.delete(complaint)
    db.session.commit()
    return True


def get_statistics():
    """Return counts used by the admin statistics cards."""
    return {
        "total": Complaint.query.count(),
        "pending": Complaint.query.filter_by(status="Pending").count(),
        "in_progress": Complaint.query.filter_by(status="In Progress").count(),
        "resolved": Complaint.query.filter_by(status="Resolved").count(),
    }
