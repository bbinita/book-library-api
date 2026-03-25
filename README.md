# Book Library API

A simple REST API for managing a book library, built with Django and Django REST Framework.

## Tech Stack
- Python
- Django
- Django REST Framework

## Setup

```bash
git clone https://github.com/bbinita/book-api.git
cd book-api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/books/` | List all books |
| POST | `/api/books/` | Create a book |
| GET | `/api/books/<id>/` | Retrieve a book |
| PUT | `/api/books/<id>/` | Update a book |
| DELETE | `/api/books/<id>/` | Delete a book |
| GET | `/api/books/?genre=FICTIONAL` | Filter books by genre |

## Genre Choices
`FICTIONAL`, `NON-FICTIONAL`, `THRILLER`, `ROMANCE`, `FANTASY`, `SELF-HELP`, `HISTORY`, `LITERARY FICTIONAL`, `SCI-FI`, `MYSTERY`, `HORROR`, `BIOGRAPHY`, `CRIME`, `ACTION`, `BUSINESS`
