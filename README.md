# Agrisite

A responsive Django website for agricultural services, advice, and customer enquiries.

## Run locally on Windows

```powershell
py -m venv env
.\env\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python agri\manage.py migrate
python agri\manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Verify

```powershell
python agri\manage.py check
python agri\manage.py test albert
```

Contact form submissions are validated and stored in SQLite. The admin area is available at `/admin/`; create a local administrator with `python agri\manage.py createsuperuser` if needed.

For production, set `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, and `DJANGO_DEBUG=false`. HTTPS redirect and secure cookies are enabled automatically when debug mode is off. Only enable `DJANGO_SECURE_HSTS_INCLUDE_SUBDOMAINS` and `DJANGO_SECURE_HSTS_PRELOAD` after confirming every subdomain will permanently use HTTPS.
