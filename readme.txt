mysite - Django polls tutorial site

Requirements
------------
Python 3.15.3 (see .python-version) and Django 6.1.4 (see requirements.txt).

Setup
-----
python3.15 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver        # http://127.0.0.1:8000/polls/ and /admin/
.venv/bin/python manage.py test polls

The SQLite database lives at ./sqlite.db (next to manage.py).
An existing database created by the old Django 1.5 "syncdb" must be upgraded once with:
.venv/bin/python manage.py migrate --fake-initial

Create an admin user with:
.venv/bin/python manage.py createsuperuser

Environment variables
---------------------
DJANGO_SECRET_KEY     secret key; required when DJANGO_DEBUG is off (a dev-only key is used otherwise)
DJANGO_DEBUG          "True" (default) or "False"
DJANGO_ALLOWED_HOSTS  comma-separated host names, needed when DJANGO_DEBUG is off
DJANGO_SQLITE_PATH    optional override for the SQLite database file
DJANGO_STATIC_ROOT    optional directory for "manage.py collectstatic"

Notes
-----
# to make your own app on same level as manage
python manage.py startapp polls

# after changing models
python manage.py makemigrations polls
python manage.py migrate
python manage.py sqlmigrate polls 0001   # shows the SQL for a migration

python manage.py check   # checks for any errors in the construction of your models
python manage.py shell   # gives us a django shell to test in

Define __str__() on your models.

Django provides a rich database lookup API that's entirely driven by keyword arguments.

Add an admin.py to each app so that admin knows it's there.
Useful admin settings: list_display, list_filter, search_fields, date_hierarchy

Django location:
python -c "import django; print(django.__path__)"

To override a template, copy it from the default directory into templates/ and make changes
(see templates/admin/base_site.html).

python manage.py runserver 0.0.0.0:8000

The render() function takes the request object as its first argument, a template name as its
second argument and a dictionary as its optional third argument, e.g.

return render(request, 'polls/detail.html', {'poll': poll})

Good practice for tests:
a separate TestClass for each model or view
a separate test method for each set of conditions you want to test
test method names that describe their function

polls/static/polls/style.css
