# College Enrollment System

A Django college enrollment demo with a sage-green dashboard, student cards,
search/filter, student profiles, enrollment form, and edit form.

## Requirements
- Python 3.10+
- pip

## Run on Windows

```bash
cd college_enrollment
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py load_sample_students
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/

Django admin: http://127.0.0.1:8000/admin/

## Run on macOS / Linux

```bash
cd college_enrollment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py load_sample_students
python manage.py createsuperuser
python manage.py runserver
```

## Notes
- Sample student records are fictional.
- The enrollment status and program lists can be edited in `students/models.py`.
- This is a classroom/demo starter project. Add authentication and authorization
  before using it with real student data.
