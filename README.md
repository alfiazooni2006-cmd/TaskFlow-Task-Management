# TaskFlow — Task Management Application

A responsive full-stack task tracker built with Python Flask, SQLite, HTML, CSS and JavaScript.

## Features
- User registration, login and logout (hashed passwords; session-based authentication)
- User-specific tasks: each account can access only its own records
- Create, read, update and delete tasks (CRUD)
- Task title, description, due date, priority and status
- Status filter, task counters, completion action and edit/delete controls
- Responsive layout for desktop and mobile
- JSON REST API consumed by browser JavaScript
- SQLite persistence and health-check endpoint

## Requirements
Python 3.9+ and pip.

## Run on Windows (VS Code)
1. Extract this ZIP and open the `task_management_application` folder in VS Code.
2. Open Terminal → New Terminal.
3. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```
4. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
5. Start the server:
   ```powershell
   python app.py
   ```
6. Open `http://127.0.0.1:5000` in your browser.
7. Register an account, sign in, and create tasks.

## REST API
All task endpoints require an authenticated session.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Health status |
| GET | `/api/tasks` | List current user's tasks |
| POST | `/api/tasks` | Create task; JSON title, description, due_date, priority |
| GET | `/api/tasks/<id>` | Retrieve owned task |
| PUT | `/api/tasks/<id>` | Update task fields/status |
| DELETE | `/api/tasks/<id>` | Delete owned task |

Valid priorities: `Low`, `Medium`, `High`. Valid statuses: `Pending`, `In Progress`, `Completed`.

## Database
SQLite database `tasks.db` is automatically created on first launch with `users` and `tasks` tables. Passwords are stored as Werkzeug password hashes. Task ownership is enforced by filtering queries using the authenticated user ID.

## Project structure
```
task_management_application/
├── app.py
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
├── templates/
│   ├── auth.html
│   └── index.html
└── static/
    ├── style.css
    └── app.js
```

## Submission checklist
- Run the application and verify registration/login.
- Add at least 3 sample tasks, edit one, complete one, delete one.
- Capture screenshots of login/register and dashboard with tasks.
- Submit the ZIP/source folder, screenshots, and the report as requested by your training portal.
- Do not claim deployment or real-time WebSocket functionality; this version runs locally and updates via API requests.

## Security note
Set a strong `SECRET_KEY` environment variable before deploying publicly. This educational starter is not hardened for production (for example, it does not include CSRF protection, rate limiting, or HTTPS configuration).
