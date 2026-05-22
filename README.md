# Internship Application Tracker Backend

Minimal FastAPI backend for the Internship Application Tracker.

## Install dependencies

Run from the `backend` folder:

```bash
cd /Users/advikvermani/Documents/VSCode/vibe-practice/backend
python3 -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the backend

```bash
cd /Users/advikvermani/Documents/VSCode/vibe-practice/backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`.

## API endpoints

- `GET /health`
- `GET /applications`
- `POST /applications`
- `PUT /applications/{id}`
- `DELETE /applications/{id}`

## Test with Swagger UI

1. Open `http://localhost:8000/docs`
2. Use `POST /applications` to create an application.
   - Example request body:
     ```json
     {
       "company": "Acme Corp",
       "role": "Software Engineer Intern",
       "status": "Applied",
       "deadline": "2026-06-15",
       "location": "Remote",
       "notes": "Follow up in two weeks"
     }
     ```
3. Use `GET /applications` to verify the application returns.

## Notes

- SQLite database file: `backend/applications.db`
- Tables are created automatically when the app starts.
- CORS is enabled for React frontend at `http://localhost:5173`.
- No authentication is included.
