# Task-Managment# Test Management Django Todo App

This repository contains a simple Django-based todo application.

## Project Structure

- `todo/` - Django project and app source code
  - `manage.py` - Django management script
  - `todo/` - main Django project package
    - `settings.py` - project settings
    - `urls.py` - URL routing
    - `views.py` - request handlers
    - `models.py` - data models
    - `templates/` - HTML templates
    - `static/` - CSS and JavaScript assets

- `tenv/` - Python virtual environment

## Setup

1. Activate the virtual environment:
   - PowerShell: `tenv\Scripts\Activate.ps1`
   - Command Prompt: `tenv\Scripts\activate.bat`

2. Install dependencies if needed:
   ```powershell
   pip install -r requirements.txt
   ```

3. Run the development server:
   ```powershell
   python manage.py runserver
   ```

## Notes

- The app appears to use SQLite (`db.sqlite3`) for local data storage.
- Templates and static assets are stored under `todo/templates` and `todo/static`.
