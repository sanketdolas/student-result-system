# 🎓 Student Result Management System

A web application built with **Python + Django + SQLite** to manage student records and auto-calculate results.

## Features
- Add / Delete Students
- Enter subject-wise marks
- Auto-calculate Total, Percentage & Grade (A+ to F)
- View result card per student
- Django Admin Panel

## Tech Stack
- Backend: Python, Django
- Database: SQLite (SQL)
- Frontend: HTML, CSS

## How to Run

```bash
# 1. Install Django
pip install django

# 2. Run migrations
python manage.py migrate

# 3. Start server
python manage.py runserver
```

Open: http://127.0.0.1:8000

## Admin Panel
URL: http://127.0.0.1:8000/admin
Username: admin
Password: admin123

## Grade Logic
| Percentage | Grade |
|---|---|
| 90–100 | A+ |
| 75–89  | A  |
| 60–74  | B  |
| 50–59  | C  |
| 40–49  | D  |
| Below 40 | F |

## Developer
Sanket Dolas | MCA Student
