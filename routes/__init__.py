"""
routes package
--------------
Routes connect URLs to controllers and choose which View (template) to render.

Each Blueprint groups related URLs:
    - main_routes    : home page
    - student_routes : /student/...
    - admin_routes   : /admin/...
They are registered onto the Flask app in app.py.
"""
