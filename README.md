# Product Management App (FastAPI + React)

A simple full-stack **Product Management CRUD application** built using **FastAPI** for the backend and **React** for the frontend.
The app allows users to **create, view, update, delete, search, filter, and sort products**, with data stored in a database.

---

##  Features

* Create, Read, Update, Delete (CRUD) products
* FastAPI backend with SQLAlchemy ORM
* React frontend with Axios
* Sorting and filtering (done client-side in the React app; the API has no search/sort endpoints)
* CORS enabled for frontend-backend communication

---

## Tech Stack

### Frontend

* React
* Axios
* HTML, CSS, JavaScript

### Backend

* FastAPI
* SQLAlchemy
* Pydantic
* Uvicorn

### Database

* Postgre SQL

---

## 📁 Project Structure

```
fastApi-crud/
│
├── frontend/        # React app
├── main.py          # FastAPI entry point
├── models.py        # Pydantic models
├── database.py      # DB connection
├── database_models.py  # SQLAlchemy table model
├── tests/           # pytest suite
└── .gitignore
```

---

## ✅ Prerequisites

* Python 3.10+
* Node.js 18+
* Git

---

## Backend Setup (FastAPI)

Open terminal in project root:

```bash
python -m venv myenv
```

Activate virtual environment:

**Windows**

```bash
myenv\Scripts\activate
```

**Mac/Linux**

```bash
source myenv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a PostgreSQL database named `fastdb`. The connection string is read from the `DATABASE_URL` environment variable (the app refuses to start without it). Copy `.env.example` to `.env`, put your own credentials in it (`.env` is gitignored), then export it, e.g. `set -a; source .env; set +a`. Tables are created automatically on startup.

Run backend:

```bash
uvicorn main:app --reload
```

Backend runs at:

```
http://localhost:8000
```

Swagger Docs:

```
http://localhost:8000/docs
```

---

## Frontend Setup (React)

Open another terminal:

```bash
cd frontend
npm install
npm start
```

Frontend runs at:

```
http://localhost:3000
```

---

## 🔗 API Endpoints

| Method | Endpoint       | Description       |
| ------ | -------------- | ----------------- |
| GET    | /products      | Get all products  |
| GET    | /products/{id} | Get product by id |
| POST   | /products      | Add product       |
| PUT    | /products/{id} | Update product    |
| DELETE | /products/{id} | Delete product    |

---

## 🧪 Sample Product JSON

```json
{
  "id": 1,
  "name": "Phone",
  "description": "Smartphone",
  "price": 699.99,
  "quantity": 10
}
```

---

##  Notes

* Backend must be running before frontend
* `node_modules` and `myenv` are ignored using `.gitignore`
* CORS configured for `http://localhost:3000`
* GET/PUT/DELETE on a missing id return 404; POST with an existing id returns 409.
* `init_db()` seeds 4 sample products when the table is empty.

---

## 📌 Future Improvements

* Authentication (Login / Signup)
* Pagination
* Deployment
* Cloud database

---

---

## Testing

The tests run offline: `tests/conftest.py` replaces the Postgres `database` module with an in-memory SQLite engine before `main` is imported, so no Postgres server is needed.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt fastapi
python -m pytest -q
```

They cover all CRUD endpoints, 422 validation, the missing-id 404s, duplicate-id 409, seeding, the `DATABASE_URL` check and the CORS rule.
