# Django Polls

A small Django tutorial app. Staff create polls and choices in the admin and
set when each poll goes live. Visitors can browse published polls, vote, and see
the results. Votes are anonymous; the app does not enforce one vote per person.

## Run locally

Requires Python 3.15.3 (see `.python-version`) and Django 6.1.4 (see
`requirements.txt`). From the repository root:

```sh
python3.15 -m venv .venv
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
| `DJANGO_SECRET_KEY` | Required when debug is off. Generate a unique, stable key for deployment and keep it out of version control. Debug mode uses a local-only fallback if unset. |
| `DJANGO_DEBUG` | On by default for local development. Set to `False` in deployment. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hostnames, without schemes or ports. Set explicitly when debug is off; with debug on, Django allows localhost and loopback by default. |
| `DJANGO_SQLITE_PATH` | Optional database path. Defaults to `sqlite.db` next to `manage.py`. |
| `DJANGO_STATIC_ROOT` | Output directory for `python manage.py collectstatic`. |

Migrations can create a fresh database without the old committed snapshot. If
you have an SQLite database from the old tutorial, back it up and set
`DJANGO_SQLITE_PATH` to a new file before following the fresh setup above.
Don't reuse credentials or keys from the legacy repository.

The development server is not for production. If you deploy, use a production
WSGI server, configure HTTPS and static-file serving, keep debug off, and review
`python manage.py check --deploy` and the
[Django deployment checklist](https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/).

## Checks

With the virtual environment active and `DJANGO_SECRET_KEY` set:

```sh
python -m pip install -r requirements-dev.txt
ruff check .
python manage.py makemigrations --check --dry-run
python manage.py test
```

The test runner uses a separate database and does not modify your local polls.

## Documentation

- [Wiki seed pages](wiki/Home.md), including [AI Lessons Learned](wiki/AI-Lessons-Learned.md) — to be published to the GitHub wiki
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)

## Licence

MIT — see [LICENSE](LICENSE).
