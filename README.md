# JUMP Bank REST API

FastAPI backend for the Bank Management System using a small layered/MVC-style
structure and in-memory storage.

## Architecture

```text
app/
  main.py              # FastAPI entry point
  routers/            # HTTP routes, request handling, status codes
  logic/              # Business rules
  data/               # In-memory storage
  models/             # Pydantic request/response models
```

Request flow:

```text
HTTP request -> router -> logic -> data -> model -> JSON response
```

## Run

From this directory:

```powershell
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

When you run that command directly, Uvicorn stays attached to the terminal. Stop
it with `Ctrl+C`.

Open the interactive API docs:

```text
http://127.0.0.1:8000/docs
```

## Endpoints

### Customers

Create customer:

```http
POST /api/v1/customers
```

```json
{
  "name": "Ada Lovelace",
  "email": "ada@example.com"
}
```

List customers:

```http
GET /api/v1/customers
```

Get customer:

```http
GET /api/v1/customers/{customer_id}
```

Update customer:

```http
PUT /api/v1/customers/{customer_id}
```

```json
{
  "name": "Ada Byron",
  "email": "ada.byron@example.com"
}
```

Deactivate customer:

```http
DELETE /api/v1/customers/{customer_id}
```

### Accounts

Create account:

```http
POST /api/v1/accounts
```

```json
{
  "customer_id": "CUST-123",
  "branch_id": "BRANCH-001",
  "opening_balance": "1000.00"
}
```

List accounts, with optional filters:

```http
GET /api/v1/accounts
GET /api/v1/accounts?branch_id=BRANCH-001
GET /api/v1/accounts?min_balance=1000
GET /api/v1/accounts?branch_id=BRANCH-001&min_balance=1000
```

`branch_id` is just a simple account field for now. There is no branch CRUD yet.

### Transactions

Transfer money:

```http
POST /api/v1/transactions/transfer
```

```json
{
  "from_account_id": "ACCT-123",
  "to_account_id": "ACCT-456",
  "amount": "25.00"
}
```

List transactions, with optional filters:

```http
GET /api/v1/transactions
GET /api/v1/transactions?start_date=2026-01-01
GET /api/v1/transactions?type=TRANSFER
GET /api/v1/transactions?start_date=2026-01-01&type=TRANSFER
```

## Implementation Ideas

The app uses a layered flow:

```text
HTTP request -> router -> logic -> data -> model -> JSON response
```

`app/main.py` creates the FastAPI app and registers each router under
`/api/v1`.

Router files translate HTTP into Python calls. For example,
`app/routers/customers.py` defines the customer endpoints, catches domain
errors, and converts them into HTTP responses like `400` or `404`.

Logic files contain business rules. For example, `customer_logic.py` rejects
duplicate customer emails, `account_logic.py` requires an account to belong to
an existing customer, and `transaction_logic.py` prevents same-account transfers
and transfers with insufficient funds.

Data files own the in-memory dictionaries. They are intentionally simple so the
storage can be replaced later without rewriting the routers.

Model files define the request and response JSON shapes using Pydantic. FastAPI
uses these models for validation, JSON conversion, and the generated `/docs`
page.

The current storage is in-memory, so all customers, accounts, and transactions
reset when the server restarts.
