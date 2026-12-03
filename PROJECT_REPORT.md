# TASK MANAGEMENT APPLICATION

## 1. Title
TaskFlow — Task Management Web Application

## 2. Abstract
TaskFlow is a responsive web application that helps an authenticated user create, organize, update and monitor personal tasks. It provides task descriptions, due dates, priority levels and progress statuses. The application uses a Flask backend, a SQLite database and JavaScript-based API communication.

## 3. Problem Statement
Users may lose track of assignments, deadlines and daily activities when tasks are maintained in scattered notes. A centralized application is needed to store tasks, update their status and view progress conveniently.

## 4. Objectives
- Provide secure account registration and sign-in.
- Allow users to create, view, edit and delete tasks.
- Track due dates, priorities and task status.
- Restrict each user to their own task records.
- Provide a simple responsive interface.
- Demonstrate API integration and dynamic data handling.

## 5. Technologies
- Frontend: HTML5, CSS3, JavaScript
- Backend: Python, Flask
- Database: SQLite
- Authentication: Flask session and Werkzeug password hashing
- API: JSON REST endpoints

## 6. Modules
1. User Authentication — register, login and logout.
2. Task Management — CRUD operations.
3. Task Tracking — priority, due date and status.
4. Dashboard — task totals and status filter.
5. REST API — communication between browser and backend.

## 7. System Architecture
Browser UI (HTML/CSS/JavaScript) → Fetch API (JSON/HTTP) → Flask routes and authentication checks → SQLite database → JSON response → dynamically updated dashboard.

## 8. Database Design
### Users
- id: Primary key
- username: Unique user name
- password_hash: Hashed password

### Tasks
- id: Primary key
- user_id: Owner / foreign key
- title: Task title
- description: Details
- due_date: Deadline
- priority: Low / Medium / High
- status: Pending / In Progress / Completed
- created_at: Creation timestamp

## 9. Workflow
1. User registers and signs in.
2. Dashboard loads tasks belonging to the signed-in account.
3. User creates a task using title, description, date and priority.
4. The frontend sends a request to Flask through Fetch API.
5. Flask validates input and persists it in SQLite.
6. User may edit, mark complete, filter or delete tasks.
7. User logs out to end the session.

## 10. Expected Outcome
A functional local full-stack task manager with authentication, user-specific data, CRUD operations, responsive design and persistent storage.

## 11. Testing
- Register with valid credentials; duplicate username should be rejected.
- Login with valid and invalid credentials.
- Create a task with title and optional details.
- Edit title, description, date and priority.
- Change task status to Completed and reopen it.
- Filter tasks by status.
- Delete a task after confirmation.
- Sign in as another account and confirm task isolation.
- Try task API while logged out; it should return authentication-required response.

## 12. Limitations and Future Enhancements
This learning version has no WebSocket-based live collaboration, email reminders, file attachments or production deployment hardening. Future enhancements may include calendar view, reminders, team sharing, CSRF protection, rate limiting and deployment with HTTPS.

## 13. Conclusion
TaskFlow demonstrates the fundamentals of full-stack web application development, including authentication, database design, REST API endpoints, CRUD functionality and responsive user interaction.
