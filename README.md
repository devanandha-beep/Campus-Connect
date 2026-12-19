# Campus Connect – College Club Collaboration Platform

A beginner-friendly Django project combining the requested Full Stack Web Application Development lab concepts in one website.

## Included lab requirements

1. **HTML & CSS webpage:** responsive Campus Connect home page, club pages, event pages and forms.
2. **JavaScript form validation:** required-field, email and profile-image checks in `static/js/validation.js`.
3. **Django project, Administration & Login:** Django admin at `/admin/`; built-in login and logout views.
4. **Django templates and dynamic content:** templates extend `base.html` and display clubs, events and user data from the database.
5. **CRUD using Django ORM:** create, read, update and delete events; admins can manage clubs, events, memberships and profiles in Django Admin.
6. **Authentication:** signup, login, logout and login-protected dashboard/profile/event actions.
7. **Profile image upload and validation:** JPG/PNG/WEBP only, max 2 MB; server-side and browser-side validation.
8. **Pagination:** clubs and events are shown six records per page.

## Requirements

- Python 3.10 or later
- VS Code
- Internet connection for the optional Google Fonts import (the site still works without it)

## Run in VS Code (Windows PowerShell)

1. Extract the ZIP file.
2. Open the extracted `Campus_Connect` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

5. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in the same terminal and retry:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```

6. Install packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

7. Create database tables:

   ```powershell
   python manage.py makemigrations clubs
   python manage.py migrate
   ```

8. Create an admin account:

   ```powershell
   python manage.py createsuperuser
   ```

   Enter the username, email (optional) and password when prompted.

9. (Optional) Add example clubs and events:

   ```powershell
   python manage.py seed_demo
   ```

10. Start the website:

   ```powershell
   python manage.py runserver
   ```

11. Open `http://127.0.0.1:8000/` in your browser.

## Useful URLs

- Home: `http://127.0.0.1:8000/`
- Signup: `http://127.0.0.1:8000/signup/`
- Login: `http://127.0.0.1:8000/login/`
- Dashboard: `http://127.0.0.1:8000/dashboard/`
- Clubs: `http://127.0.0.1:8000/clubs/`
- Events: `http://127.0.0.1:8000/events/`
- Profile: `http://127.0.0.1:8000/profile/`
- Django Admin: `http://127.0.0.1:8000/admin/`

## CRUD demonstration

- **Create:** log in and click “Add event” on the Events page.
- **Read:** open the Clubs and Events pages or Django Admin.
- **Update:** edit an event you created (or log in as admin).
- **Delete:** delete an event you created (or log in as admin).
- **Club CRUD:** use Django Admin → Clubs to add, edit and delete club records.

## Notes

- SQLite database `db.sqlite3` is created after migrations.
- Uploaded profile images are stored under `media/profile_images/`.
- This project uses Django's built-in `User` model and authentication system.
- For classroom/local demonstration, `DEBUG=True` is enabled. Before public deployment, set a secure secret key, `DEBUG=False`, configure `ALLOWED_HOSTS`, HTTPS and production static/media storage.
- Use POST requests for logout and delete actions; this follows Django's CSRF protection.
