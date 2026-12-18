# Digital Subscriptions Manager API

> **Live demo:** <https://momen-demo-subscriptions.vercel.app>
>
> Demo login - Email: `demo@demo.com` | Password: `Demo1234!`
>
> Seeded with realistic data so every page has something to show.



A Django REST API for tracking digital subscriptions: price, billing cycle (monthly or yearly), category and next payment date, with payment history and invoice PDFs.

## What is in the code

- Custom user model with registration, profile and JWT login (Simple JWT)
- `Subscription` model: name, category, price, billing cycle, next payment date
- Apps: accounts, subscriptions, categories, dashboard, Calendar, Notifications, Profile, Payment, reports
- Payment history and an invoice PDF endpoint (ReportLab)
- Pagination and filtering (django-filter)
- Swagger and ReDoc documentation (drf-yasg)

## Tech stack

Python, Django, Django REST Framework, Simple JWT, django-filter, drf-yasg, ReportLab, python-decouple, PostgreSQL.

## Setup

Requirements: Python 3.10+ and PostgreSQL. The repository has no `requirements.txt`.

1. Clone and install:

```bash
git clone https://github.com/Momen-elagamy/Digital-Subscriptions-Manager.git
cd Digital-Subscriptions-Manager
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install django djangorestframework djangorestframework-simplejwt django-filter drf-yasg psycopg2-binary python-decouple reportlab
```

2. Configure the database **before migrating**. Create a PostgreSQL database and a `.env` file in the project root. These names are read in `digital_manager/settings.py`. The values below are the defaults, except the password, which defaults to a development value in the file:

```
DB_NAME=digital_manager
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
```

3. Migrate and run:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

`SECRET_KEY` and `DEBUG = True` are development values in `settings.py`; change them before any deployment.

## API

| Path | What it does |
|---|---|
| `/auth/register/` | Register |
| `/auth/api/token/`, `/auth/api/token/refresh/` | JWT login and refresh |
| `/auth/profile/` | User profile |
| `/subscriptions/`, `/categories/` | Subscriptions and categories |
| `/dashboard/`, `/Calendar/`, `/Notifications/`, `/reports/` | Summary, calendar, alerts, reports |
| `/Payment/history/`, `/Payment/invoice/<id>/` | Payment history, invoice PDF |
| `/swagger/`, `/redoc/` | API documentation |

## Tests

Test files exist in several apps but contain no test cases, so `python manage.py test` runs 0 tests.

## Verification note

Setup below was checked in a clean Python 3.10 virtual environment with `manage.py check` and `migrate`, using a temporary in-memory SQLite database in place of PostgreSQL. A real PostgreSQL server was not available, so the PostgreSQL steps were not run.
