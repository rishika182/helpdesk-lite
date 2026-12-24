# 🎫 HelpDesk Lite

**A support-ticket tracker with a REST API, live status counts and configurable response-time rules.**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-REST%20API-000000?logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-database-003B57?logo=sqlite)
![Tested with](https://img.shields.io/badge/tested%20with-pytest%20%7C%20Selenium-0A9EDC)

## ✨ Features
- **Ticket management:** create tickets, set a priority and update status
- **Dashboard:** counts of Open, In Progress and Resolved tickets
- **Configurable rules:** change response-time limits without editing code
- **Overdue detection:** flags tickets that exceed their priority's limit
- **Input validation:** invalid requests are rejected with clear error messages

## 🏗️ How it works
```mermaid
flowchart LR
    A[Web page<br>HTML + JavaScript] -->|JSON over HTTP| B[Flask REST API]
    B -->|SQL| C[(SQLite)]
```
![HelpDesk Lite dashboard with sample tickets](screenshot.png)

| Priority | Default response limit |
|---|---|
| High | 4 hours |
| Medium | 24 hours |
| Low | 72 hours |

## 🚀 Getting started (Windows PowerShell)
```powershell
git clone https://github.com/rishika182/helpdesk-lite.git
cd helpdesk-lite
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python api.py
```
Then open http://127.0.0.1:5000

## 🔌 API
| Method | Endpoint | Purpose | Body |
|---|---|---|---|
| GET | `/tickets` | List tickets with overdue flag | |
| POST | `/tickets` | Create a ticket | `{"title": "Wifi down", "priority": "High"}` |
| PATCH | `/tickets/<id>` | Change status | `{"status": "Resolved"}` |
| GET | `/rules` | View response limits | |
| PATCH | `/rules/<priority>` | Change a limit | `{"sla_hours": 8}` |
| GET | `/stats` | Ticket counts by status | |

## 🧪 Testing
```powershell
.\.venv\Scripts\python -m pytest
```
16 tests cover the API, validation, overdue rules and one end-to-end browser flow (needs Google Chrome).

Defects found and fixed are recorded in the [defect log](DEFECT_LOG.md). Common problems are covered in [troubleshooting](TROUBLESHOOTING.md).

## 📁 Project structure
```
api.py          REST API and business rules
db.py           Database schema
index.html      Web page and dashboard
test_api.py     API tests
test_ui.py      Selenium browser test
```

## 🔭 Possible improvements
- User login and roles
- Filtering and search
- Charts for ticket trends

---
*A learning project by [Rishika Chowdary](https://github.com/rishika182).*
