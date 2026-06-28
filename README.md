# Hostel Complaint Management System

A web application for managing hostel complaints, built with **Flask** and **MySQL**
following a clean **MVC** (Model–View–Controller) architecture. Students can submit
and track complaints; admins can view, filter, update the status of, and delete them.

> Developed as part of the DBMS Lab (Lab 10).

---

## Features

### Student
- Dashboard with complaint statistics (total, pending, in progress, resolved)
- Submit a new complaint (title, description, category)
- View all complaints (newest first) with search
- Edit an existing complaint
- Delete a complaint

### Admin
- Dashboard with complaint statistics
- View all complaints and filter by status
- Update a complaint's status (`Pending` → `In Progress` → `Resolved`)
- Delete any complaint

**Categories:** Water, Electricity, Internet, Cleaning, Furniture, Robbery
**Statuses:** Pending, In Progress, Resolved

---

## Tech Stack

- **Backend:** Python, Flask 3
- **Database:** MySQL (via Flask-SQLAlchemy + PyMySQL)
- **Frontend:** Jinja2 templates, HTML, CSS

---

## Project Structure

```
hostel_complaint_system/
├── app.py                  # Application entry point (Flask app factory)
├── config.py               # Database & Flask configuration
├── requirements.txt        # Python dependencies
├── models/
│   ├── __init__.py         # SQLAlchemy db instance
│   └── complaint.py        # Complaint model (the "Model" layer)
├── controllers/            # Business logic (the "Controller" layer)
│   ├── student_controller.py
│   └── admin_controller.py
├── routes/                 # URL endpoints / Blueprints
│   ├── main_routes.py
│   ├── student_routes.py
│   └── admin_routes.py
├── templates/              # Jinja2 templates (the "View" layer)
│   ├── base.html
│   ├── index.html
│   ├── partials/
│   ├── student/
│   └── admin/
└── static/
    └── css/style.css
```

---

## Prerequisites

- Python 3.10+
- A running MySQL server (e.g. XAMPP / WAMP / standalone MySQL)

---

## Setup & Run

1. **Clone / open the project**

   ```bash
   cd hostel_complaint_system
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the database**

   Edit [config.py](config.py) if your MySQL credentials differ from the defaults:

   ```python
   DB_HOST = "localhost"
   DB_USER = "root"
   DB_PASSWORD = ""        # set your MySQL password here
   DB_NAME = "hostel_db"
   ```

   > The app **auto-creates** the `hostel_db` database and the `complaint` table
   > on first run, so no manual SQL is required.

5. **Run the application**

   ```bash
   python app.py
   ```

6. **Open in your browser**

   ```
   http://127.0.0.1:5000
   ```

---

## Notes

- This is a learning/lab project; there is no authentication layer — the
  student and admin areas are open and intended for demonstration.
- `SECRET_KEY` and DB credentials in `config.py` are placeholders. For any real
  deployment, move secrets to environment variables and never commit them.
