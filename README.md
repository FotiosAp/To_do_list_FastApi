# FastAPI Todos CRUD API

A backend REST API for managing a todo list built with **FastAPI** and **Pydantic**. It implements full CRUD operations, request/response validation, partial updates, and `404` error handling using an in-memory store (`all_todos`) for learning and demo purposes.

## Features

- **Full CRUD endpoints** for todos (`GET`, `POST`, `PUT`, `DELETE`)
- **Schema separation** with Pydantic models (`TodoBase`, `TodoCreate`, `Todo`, `TodoUpdate`)
- **Priority levels** via `IntEnum` (`HIGH = 1`, `MEDIUM = 2`, `LOW = 3`, default `LOW`)
- **Partial updates** using `model_dump(exclude_unset=True)` and `setattr` so omitted fields are not overwritten
- **Optional query filtering** (`first_n`) on `GET /todos`
- **Interactive API docs** out of the box via Swagger UI (`/docs`) and ReDoc (`/redoc`)

## Tech Stack

- Python 3
- FastAPI
- Pydantic (`BaseModel`, `Field`)
- Uvicorn (ASGI server)

## Project Structure

```text
.
├── main.py
├── .gitignore
└── README.md
