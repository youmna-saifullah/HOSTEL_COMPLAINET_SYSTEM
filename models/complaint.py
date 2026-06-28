"""
models/complaint.py
-------------------
The Complaint model = the "Model" layer of MVC.

It defines the database table structure. SQLAlchemy maps this Python class
to the `complaint` table inside hostel_db. Controllers talk ONLY to this
model (never raw SQL), and views never touch it directly.
"""

from datetime import datetime

from models import db

# ----- Allowed value sets (kept here so the whole app shares one source) -----
CATEGORIES = ["Water", "Electricity", "Internet", "Cleaning", "Furniture", "Robbery"]
STATUSES = ["Pending", "In Progress", "Resolved"]


class Complaint(db.Model):
    """Represents a single hostel complaint row."""

    __tablename__ = "complaint"

    # Required fields from the specification.
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(50), nullable=False, default="Pending")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        """Convenience helper used when passing data to templates."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "category": self.category,
            "status": self.status,
            "created_at": self.created_at.strftime("%Y-%m-%d %H:%M")
            if self.created_at
            else "",
        }

    def __repr__(self):
        return f"<Complaint {self.id} - {self.title} ({self.status})>"
