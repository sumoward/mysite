# Django Polls

A small Django tutorial app. Staff create polls and choices in the admin and
set when each poll goes live. Visitors can browse published polls, vote, and see
the results. Votes are anonymous; the app does not enforce one vote per person.

## Run locally

Requires Python 3.10–3.14 and Django 5.2 LTS. From the repository root:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

export DJANGO_SECRET_KEY="$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"
export DJANGO_DEBUG=1
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

On Windows, activate with `.venv\Scripts\Activate.ps1` in PowerShell and set
the same environment variables with `$env:NAME = "value"`.

Open [the admin](http://127.0.0.1:8000/admin/) and add a poll with a publication
time in the past and at least two choices. Then visit
[the polls page](http://127.0.0.1:8000/polls/) to vote.

| Environment variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | Required. Generate a new key and keep it out of version control. Use a stable key for a deployment. |
| `DJANGO_DEBUG` | Defaults to off. Set to `1` only for local development. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hostnames, without schemes or ports. Set explicitly when debug is off; with debug on, Django allows localhost and loopback by default. |

Migrations create a fresh local database in `db.sqlite3`. The old `sqlite.db`
was not managed by migrations and isn't upgraded automatically. Keep a backup
if you need to recover old poll data, and don't reuse credentials or keys from
the legacy repository.

The development server is not for production. If you deploy, use a production
WSGI server, configure HTTPS and static-file serving, keep debug off, and review
`python manage.py check --deploy` and the
[Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/).

## Checks

With the virtual environment active and `DJANGO_SECRET_KEY` set:

```sh
python -m pip install -r requirements-dev.txt
ruff check .
python manage.py makemigrations --check --dry-run
python manage.py test
```

The test runner uses a separate database and does not modify your local polls.
