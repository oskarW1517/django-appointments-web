# Clinic Appointments - Django Web App

Server-rendered Django 4.2 web app for booking doctor appointments.
Patients and doctors register separately, get role-based profiles, and
patients can create, edit and cancel appointments.

The same domain was later rebuilt as a REST API - see the companion
repo `django-appointments-api`.

## Features

- Two user roles (patient, doctor) managed with Django groups and
  separate registration forms
- Doctor profile with specialisation tags, availability and medical
  degree; patient profile with insurance info and picture upload
- Appointment CRUD with a status workflow: planned / confirmed / done /
  canceled
- Bootstrap 5 UI via django-crispy-forms
- 12 migrations showing the model evolution

## Run it

    python -m venv venv
    venv\Scripts\activate        (Windows) or source venv/bin/activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver

## Notes

- `settings.py` uses the standard `django-insecure-...` development
  secret key and SQLite; both should be swapped before any real
  deployment.
- The project is a learning exercise and unfinished by design: the web
  UI is basic and some views are stubs.
- Source comments are in Polish.
