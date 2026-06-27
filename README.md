# Store Management System API

A FastAPI backend for a store management system, built as a beginner project covering CRUD operations, database integration, JWT authentication, and role-based access control.

## Features

- **User Authentication** — Signup & login with JWT tokens, passwords hashed with bcrypt
- **Role-Based Access Control** — `admin`, `employee`, and `customer` roles with different permissions
- **Product Catalog (CRUD)** — Create, read, update, delete products
- **Order Management (CRUD)** — Place orders, view order history, update order status, automatic stock deduction
- **Warehouse Management (CRUD)** — Track stock levels per warehouse location
- **Swagger UI** — Auto-generated interactive API docs at `/docs`

## Tech Stack

- **FastAPI** — web framework
- **SQLAlchemy** — ORM
- **SQLite** — database (no separate DB server needed — works out of the box)
- **Pydantic** — request/response validation
- **python-jose** — JWT token handling
- **passlib + bcrypt** — password hashing

## Project Structure

```
app/
├── api/v1/
│   ├── auth.py          # signup & login routes
│   ├── auth_utils.py     # JWT creation/decoding, role-checking dependency
│   └── store.py          # product, order, warehouse routes
├── db/
│   └── base.py            # SQLAlchemy engine & session setup
├── models/                 # SQLAlchemy table definitions
│   ├── user.py
│   ├── product.py
│   ├── order.py
│   └── warehouse.py
├── repository/              # DB query logic (CRUD functions)
│   ├── user.py
│   ├── product.py
│   ├── order.py
│   └── warehouse.py
├── schemas/                  # Pydantic request/response models
│   ├── user.py
│   ├── product.py
│   ├── order.py
│   └── warehouse.py
├── config.py                  # app settings
├── seed.py                     # populates sample data for demo/testing
└── main.py                      # FastAPI app entry point
```

## Setup & Run

### 1. Clone the repo
```bash
git clone <your-repo-url>
cd store-management-system
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Seed the database with sample data (optional but recommended for demo)
```bash
python -m app.seed
```
This creates:
- `admin` / `admin123` (role: admin)
- `alice` / `alice123` (role: customer)
- 3 sample products

### 5. Run the server
```bash
uvicorn app.main:app --reload
```

### 6. Open Swagger UI
Visit **http://127.0.0.1:8000/docs** in your browser to explore and test every endpoint interactively.

## API Overview

| Endpoint | Method | Access | Description |
|---|---|---|---|
| `/api/v1/auth/signup` | POST | Public | Create a new user |
| `/api/v1/auth/login` | POST | Public | Log in, get JWT token |
| `/api/v1/store/products` | GET | Public | List all products |
| `/api/v1/store/products` | POST | Admin/Employee | Create a product |
| `/api/v1/store/products/{id}` | PUT | Admin/Employee | Update a product |
| `/api/v1/store/products/{id}` | DELETE | Admin | Delete a product |
| `/api/v1/store/orders` | POST | Logged-in user | Place an order |
| `/api/v1/store/orders/me` | GET | Logged-in user | View my orders |
| `/api/v1/store/orders` | GET | Admin/Employee | View all orders |
| `/api/v1/store/warehouses` | POST | Admin/Employee | Add warehouse stock entry |

## How to Test with Swagger UI

1. Go to `/docs`
2. Use `POST /api/v1/auth/login` with username `alice`, password `alice123`
3. Copy the `access_token` from the response
4. Click the **Authorize** button (top right) and paste the token
5. Now try placing an order via `POST /api/v1/store/orders`

## Frontend

A single-page frontend lives in `frontend/index.html` — no build step, no npm install. It covers:
- Sign up / log in (JWT stored for the session)
- Browse the catalog with stock-status stamps (in stock / low stock / sold out)
- Place orders with a quantity stepper
- View your own order history as receipt-style tickets
- Admin/employee panel to add new products to the catalog (only shown if your account role allows it)

### Run it

1. Make sure the backend is running first (`uvicorn app.main:app --reload`) — it listens on `http://127.0.0.1:8000` by default.
2. Open `frontend/index.html` directly in your browser (double-click it, or right-click → Open with → your browser).
3. At the bottom of the page there's an **API base URL** field — it defaults to `http://127.0.0.1:8000`, which matches the backend's default. Only change this if you ran the backend on a different host/port.
4. Log in with a seeded account (`alice` / `alice123`) or sign up for a new one.

If the page shows "offline" in the top-right corner, it means it can't reach the backend — make sure `uvicorn` is still running in your terminal.

## Notes

- The database is SQLite (`store.db`), created automatically on first run — no separate DB server setup needed.
- For production, you'd swap the `DATABASE_URL` in `config.py` for a real Postgres/MySQL connection string and move secrets into environment variables.
- CORS is wide open (`allow_origins=["*"]`) in `main.py` so the frontend can call the API regardless of how it's opened. Lock this down if you ever deploy this for real.
