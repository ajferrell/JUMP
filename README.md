# JUMP Bank REST API

Minimal FastAPI backend slice for the Bank Management System.

## Architecture

```text
app/
  main.py              # FastAPI entry point
  routers/            # HTTP routes and status codes
  logic/              # Business rules
  data/               # In-memory storage
  models/             # Pydantic request/response models
```

Request flow:

```text
HTTP request -> router -> logic -> data -> JSON response
```

## Run

From this directory:

```powershell
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

When you run that command directly, Uvicorn stays attached to the terminal. Stop it with `Ctrl+C`.

Open the interactive API docs:

```text
http://127.0.0.1:8000/docs
```

## Endpoints

Create a customer:

```http
POST /api/v1/customers
```

```json
{
  "name": "Ada Lovelace",
  "email": "ada@example.com"
}
```

Get a customer:

```http
GET /api/v1/customers/{customer_id}
```

The current storage is in-memory, so customers reset when the server restarts.
