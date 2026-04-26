# Task Manager API

A RESTful Task Manager API built with **FastAPI**, **SQLAlchemy**, and **MySQL**.

## Features

- **CRUD Operations** — Create, Read, Update, and Delete tasks
- **Pagination** — Retrieve tasks with `skip` and `limit` query parameters
- **Auto-incrementing IDs** — IDs are reassigned sequentially after deletion
- **Interactive Docs** — Auto-generated Swagger UI at `/docs`

## Tech Stack

- **FastAPI** — Modern, high-performance Python web framework
- **SQLAlchemy** — ORM for database interaction
- **MySQL** — Relational database backend
- **Pydantic** — Data validation and serialization
- **Uvicorn** — ASGI server

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Dhathatreya/Task-Manager-API.git
cd Task-Manager-API
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate          # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database

1. Make sure MySQL is running
2. Create the database:
   ```sql
   CREATE DATABASE task_manager;
   ```
3. Copy `.env.example` to `.env` and update with your MySQL credentials:
   ```bash
   cp .env.example .env
   ```

### 5. Run the server

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

## API Endpoints

| Method   | Endpoint           | Description                  |
| -------- | ------------------ | ---------------------------- |
| `GET`    | `/`                | Health check                 |
| `GET`    | `/tasks`           | Get all tasks                |
| `GET`    | `/tasks?skip=0&limit=2` | Get tasks with pagination |
| `POST`   | `/tasks`           | Create a new task            |
| `GET`    | `/tasks/{task_id}` | Get a task by ID             |
| `PUT`    | `/tasks/{task_id}` | Update task completion status|
| `DELETE` | `/tasks/{task_id}` | Delete a task                |

## Request/Response Examples

### Create a task
```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"description": "Buy groceries", "is_complete": false}'
```

### Response
```json
{
  "description": "Buy groceries",
  "is_complete": false,
  "id": 0
}
```

## Project Structure

```
├── main.py           # FastAPI app and route definitions
├── database.py       # Database engine and session config
├── models.py         # SQLAlchemy ORM models
├── schemas.py        # Pydantic request/response schemas
├── check_db.py       # Utility to inspect database contents
├── test_api.py       # API integration tests
├── requirements.txt  # Python dependencies
├── .env.example      # Environment variable template
└── README.md
```

## License

This project is open source and available under the [MIT License](LICENSE).
