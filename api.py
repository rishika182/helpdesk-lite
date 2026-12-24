"""HelpDesk Lite - steps 2-3: REST API, business rules and overdue flags."""
from flask import Flask, jsonify, request, send_from_directory
from db import connect

app = Flask(__name__)
app.config["DB"] = "helpdesk.db"
STATUSES = ("Open", "In Progress", "Resolved")

def run(sql, args=()):
    con = connect(app.config["DB"])
    try:
        with con:
            cur = con.execute(sql, args)
            return cur.fetchall(), cur.lastrowid, cur.rowcount
    finally:
        con.close()

def json_object():
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else {}

@app.get("/")
def home():
    return send_from_directory(app.root_path, "index.html")

@app.get("/stats")
def stats():
    rows, _, _ = run("SELECT status, COUNT(*) FROM tickets GROUP BY status")
    return jsonify(dict(rows))

@app.get("/tickets")
def list_tickets():
    # A ticket is overdue if it was open (or took) longer than its rule allows.
    rows, _, _ = run("""
        SELECT t.id, t.title, t.priority, t.status,
               (julianday(COALESCE(t.resolved_at, 'now')) - julianday(t.created_at)) * 24
               > r.sla_hours
        FROM tickets t JOIN rules r ON r.priority = t.priority
        ORDER BY t.id""")
    keys = ("id", "title", "priority", "status", "overdue")
    return jsonify([dict(zip(keys, (*r[:4], bool(r[4])))) for r in rows])

@app.get("/rules")
def list_rules():
    rows, _, _ = run("SELECT priority, sla_hours FROM rules")
    return jsonify(dict(rows))

@app.patch("/rules/<priority>")
def update_rule(priority):
    hours = json_object().get("sla_hours")
    if type(hours) is not int or not 0 < hours <= 720:
        return jsonify(error="sla_hours must be a whole number from 1 to 720"), 400
    _, _, changed = run("UPDATE rules SET sla_hours = ? WHERE priority = ?", (hours, priority))
    if not changed:
        return jsonify(error="priority not found"), 404
    return jsonify(priority=priority, sla_hours=hours)

@app.post("/tickets")
def create_ticket():
    data = json_object()
    title_value = data.get("title")
    title = title_value.strip() if isinstance(title_value, str) else ""
    priority = data.get("priority")
    if not title or priority not in ("High", "Medium", "Low"):
        return jsonify(error="title and a priority of High, Medium or Low are required"), 400
    _, new_id, _ = run("INSERT INTO tickets (title, priority) VALUES (?, ?)", (title, priority))
    return jsonify(id=new_id), 201

@app.patch("/tickets/<int:ticket_id>")
def update_status(ticket_id):
    status = json_object().get("status")
    if status not in STATUSES:
        return jsonify(error="status must be Open, In Progress or Resolved"), 400
    _, _, changed = run(
        """UPDATE tickets SET status = ?,
           resolved_at = CASE
               WHEN ? = 'Resolved' THEN COALESCE(resolved_at, CURRENT_TIMESTAMP)
               ELSE NULL
           END
           WHERE id = ?""", (status, status, ticket_id))
    if not changed:
        return jsonify(error="ticket not found"), 404
    return jsonify(id=ticket_id, status=status)

if __name__ == "__main__":
    app.run(debug=True)
