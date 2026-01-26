# Patient Management System API

A **FastAPI + Pydantic** project for managing patient health records with CRUD operations, automatic BMI/health verdict, and sorting.

## Highlights

- **CRUD**: Create / Read / Update / Delete patients
- **Computed health fields**: BMI + verdict (Underweight / Normal / Overweight / Obese)
- **Sorting**: by `weight`, `height`, or `bmi`
- **Validation**: Pydantic models for clean request handling
- **Storage**: JSON file (`patients.json`) for learning/demo

## Quick Start (Windows)

```bash
python -m venv myvenv
myvenv/Scripts/activate
pip install fastapi uvicorn pydantic
```

## Run

**Run the learning app (`api1.py`)**

```bash
uvicorn api1:app --reload
```

**Run the main Patient API (`main.py`)**

```bash
uvicorn main:app --reload
```

Open:
- **API**: `http://127.0.0.1:8000`
- **Swagger UI**: `http://127.0.0.1:8000/docs`

## API Endpoints (main)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/patients` | Get all patients |
| GET | `/patients/{id}` | Get patient by ID |
| GET | `/sort?sort-by=weight&order=asc` | Sort patients |
| POST | `/create` | Create new patient |
| PUT | `/update/{id}` | Update patient (partial update supported) |
| DELETE | `/delete/{id}` | Delete patient |

## Example Requests

**Sort by BMI (descending)**

```text
GET /sort?sort-by=bmi&order=desc
```

**Create a patient**

```json
{
  "id": "P007",
  "name": "John Doe",
  "city": "New York",
  "age": 30,
  "gender": "male",
  "height": 1.75,
  "weight": 70
}
```

## Project Structure

- `main.py`: Patient Management API (CRUD + sorting)
- `api1.py`: First FastAPI practice app
- `patients.json`: Data store
- `pydantic_Indepth.py`, `nested_models.py`, `Learn-Pydantic.py`: Pydantic learning files

## Tech Stack

- FastAPI
- Pydantic
- Uvicorn
