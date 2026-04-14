# URL Shortener

A simple URL shortener built with **FastAPI**, **PostgreSQL**, **Redis**, **SQLAlchemy**, and **Docker**.

This project takes a long URL, generates a short code, stores the mapping in a PostgreSQL database, and redirects users when the short URL is opened.

---

## Features

- Shorten long URLs
- Redirect short URLs to original URLs
- Store URL mappings in PostgreSQL
- Track click counts
- Use Redis as part of the project stack
- Run PostgreSQL and Redis with Docker
- Test API easily using FastAPI Swagger UI

---

## Tech Stack

- **Backend:** FastAPI
- **Database:** PostgreSQL
- **Cache / Service:** Redis
- **ORM:** SQLAlchemy
- **Validation:** Pydantic
- **Server:** Uvicorn
- **Containerization:** Docker Compose

---

## Project Structure

```text
url-shortener/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── db.py
│   ├── models.py
│   ├── schemas.py
│   ├── shortener.py
│   └── routes.py
├── .env
├── .gitignore
├── requirements.txt
└── docker-compose.yml
