# Patient Management System API

A RESTful API built with **FastAPI** and **Pydantic** for managing patient health records.

## Features

- CRUD operations (Create, Read, Update, Delete)
- Automatic BMI calculation and health verdict
- Sort patients by weight, height, or BMI
- Pydantic validation for all inputs

## Installation

```bash
# Create virtual environment
python -m venv myvenv

# Activate (Windows)
myvenv\Scripts\activate

# Install dependencies
pip install fastapi uvicorn pydantic
```

## Run the Server

```bash
uvicorn main:app --reload
```

API available at: `http://127.0.0.1:8000`

Swagger docs: `http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/patients` | Get all patients |
| GET | `/patients/{id}` | Get patient by ID |
| GET | `/sort?sort-by=weight&order=asc` | Sort patients |
| POST | `/create` | Create new patient |
| PUT | `/update/{id}` | Update patient |
| DELETE | `/delete/{id}` | Delete patient |

## Tech Stack

- FastAPI
- Pydantic
- Uvicorn
