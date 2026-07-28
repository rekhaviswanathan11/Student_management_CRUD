# Student Management Web Application

A full CRUD (Create, Read, Update, Delete) application:

| Layer      | Technology                     |
|------------|---------------------------------|
| Frontend   | React (JavaScript)              |
| Backend    | Python FastAPI                  |
| Database   | SQL (SQLite, via SQLAlchemy ORM)|

```
student-management/
├── backend/
│   ├── main.py         <- API routes (Create/Read/Update/Delete)
│   ├── models.py       <- SQL table definition
│   ├── schemas.py       <- shape of JSON request/response bodies
│   ├── database.py      <- DB connection setup
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── api.js               <- all HTTP calls to the backend
    │   ├── App.jsx               <- main component, holds state
    │   ├── App.css
    │   ├── index.js
    │   └── components/
    │       ├── StudentForm.jsx    <- Create / Update form
    │       ├── StudentList.jsx    <- Read (all) table
    │       └── StudentDetail.jsx  <- Read (one) modal
    ├── public/index.html
    └── package.json
```

## How the pieces talk to each other

```
React (localhost:3000)  --HTTP request-->  FastAPI (localhost:8000)  --SQL-->  SQLite (students.db)
React (localhost:3000)  <--HTTP response--  FastAPI (localhost:8000)  <--rows--  SQLite (students.db)
```

- **Create**: React sends `POST /students` with a JSON body → FastAPI validates it → SQLAlchemy runs `INSERT` → new row's data comes back as the HTTP response.
- **Read all**: React sends `GET /students` → SQLAlchemy runs `SELECT * FROM students` → JSON array comes back.
- **Read one**: React sends `GET /students/5` → SQLAlchemy runs `SELECT ... WHERE id = 5` → JSON object comes back.
- **Update**: React sends `PUT /students/5` with a JSON body → SQLAlchemy runs `UPDATE ... WHERE id = 5` → updated row comes back.
- **Delete**: React sends `DELETE /students/5` → SQLAlchemy runs `DELETE ... WHERE id = 5` → `204 No Content` comes back.

## Step-by-Step: Running the project

### Prerequisites
- Python 3.9+ installed
- Node.js 16+ and npm installed

### Step 1 — Start the backend

```bash
cd student-management/backend
pip install -r requirements.txt
uvicorn main:app --reload
```

You should see:
```
Uvicorn running on http://127.0.0.1:8000
```

A file called `students.db` will automatically appear in the `backend/` folder — that's your SQL database (no separate install needed).

**Verify it works:** open http://localhost:8000/docs in your browser. FastAPI auto-generates an interactive page where you can test every endpoint (POST, GET, PUT, DELETE) directly, before you even touch React.

### Step 2 — Start the frontend

Open a **new** terminal (keep the backend running in the first one):

```bash
cd student-management/frontend
npm install
npm start
```

This opens http://localhost:3000 in your browser automatically.

### Step 3 — Use the app
- Fill the form at the top and click **Add Student** → creates a record.
- The table below lists every student (fetched from the backend on load).
- Click **View** → fetches and shows that one student's full details in a popup.
- Click **Edit** → pre-fills the form; click **Save Changes** → updates that record.
- Click **Delete** → removes that record after confirmation.

### Troubleshooting
- **"Could not reach the server"** in the React app → make sure `uvicorn` is still running on port 8000.
- **CORS error in browser console** → make sure you're running the frontend on `localhost:3000` (that's the origin whitelisted in `backend/main.py`). If you use a different port, update `allow_origins` in `main.py`.
- Want a real production database instead of SQLite? Change one line in `backend/database.py` (`SQLALCHEMY_DATABASE_URL`) to point at PostgreSQL/MySQL — nothing else needs to change, that's the benefit of using an ORM.

## Next steps you could add
- Search/filter students by name or course
- Pagination for large student lists
- Authentication (login) before allowing edits/deletes
- Deploy backend (Render/Railway) and frontend (Vercel/Netlify)
