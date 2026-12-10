# Heart Care Center – Multispeciality Hospital Trust (Django)

## 1. Requirements
- Python 3.10 or newer
- pip

## 2. Set up a virtual environment
```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

## 3. Configure environment (optional for development)
Copy `.env.example` to `.env` (or export the variables). For local development the defaults work. For production set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0` and `DJANGO_ALLOWED_HOSTS`.

## 4. Database migrations
```bash
python manage.py makemigrations hospital   # only needed if migrations/ is empty
python manage.py migrate
python manage.py seed_hospital             # loads departments, facilities and doctors from the brief
```

## 5. Create a superuser
```bash
python manage.py createsuperuser
```

## 6. Run the development server
```bash
python manage.py runserver
```

## 7. Access the site
- Website: http://127.0.0.1:8000/
- Django Admin: http://127.0.0.1:8000/admin/ (log in with the superuser)

In the admin you can manage doctors (photos, qualifications, experience), departments, facilities, appointments (change status: Pending, Confirmed, Completed, Cancelled) and contact enquiries.

## Notes before publishing
- Confirm the secondary phone numbers (+91 6376149155, +91 9784885400) and the WhatsApp number in `config/settings.py`.
- Add hospital photographs to `static/images/` (hero background: `hero.jpg`) and doctor photos via the admin.
- Doctor details are taken from the hospital brief only; nothing has been invented.
