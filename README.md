# Databases with FastAPI & API Testing

## Project Description
This project implements a RESTful CRUD API using FastAPI and SQLite. It allows users to create, retrieve, update, and delete notes.

## Technologies Used
- Python 3.12
- FastAPI
- SQLite
- SQLAlchemy
- Pytest
- HTTPX

## Features
- Create Notes
- View All Notes
- View Notes by ID
- Update Notes
- Delete Notes
- Error Handling (404)
- Request Validation (422)
- Automated API Testing using Pytest

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /notes | Create a note |
| GET | /notes | Get all notes |
| GET | /notes/{note_id} | Get a specific note |
| PUT | /notes/{note_id} | Update a note |
| DELETE | /notes/{note_id} | Delete a note |

## Installation

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python -m uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` to test the API.

## Run Tests

```bash
python -m pytest -v
```

## Database
SQLite database is used to store notes locally.

## Author
Divya Kamala