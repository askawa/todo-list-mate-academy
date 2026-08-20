# TODO list

A small Django application for managing tasks and their tags.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export SECRET_KEY="replace-with-a-long-random-secret"
export DEBUG=True
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/>.

## Tests

```bash
export SECRET_KEY="replace-with-a-long-random-secret"
python manage.py test
```
