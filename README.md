# HelpDesk Lite
A small support-ticket tracker: Python, Flask, SQLite and plain JavaScript.

## Run
    python -m pip install -r requirements.txt
    python api.py
Open http://127.0.0.1:5000

## Test
    python -m pytest

## API
| Method | Address | Purpose |
|---|---|---|
| GET | /tickets | List tickets with overdue flag |
| POST | /tickets | Create: title, priority |
| PATCH | /tickets/<id> | Change status |
| GET | /rules | Response-time limits |
| PATCH | /rules/<priority> | Change sla_hours |
| GET | /stats | Ticket count by status |
