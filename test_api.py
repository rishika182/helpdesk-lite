import pytest
from api import app, run

@pytest.fixture
def client(tmp_path):
    app.config["DB"] = str(tmp_path / "test.db")   # never touches your real data
    return app.test_client()

def add(client, priority="High"):
    return client.post("/tickets", json={"title": "Test", "priority": priority})

def test_create_ticket(client):
    assert add(client).status_code == 201
    assert client.get("/tickets").json[0]["status"] == "Open"

@pytest.mark.parametrize("body", [{}, {"title": " ", "priority": "High"},
                                  {"title": "x", "priority": "Urgent"}, [1]])
def test_bad_ticket_rejected(client, body):
    assert client.post("/tickets", json=body).status_code == 400

def test_resolve_updates_stats(client):
    add(client)
    client.patch("/tickets/1", json={"status": "Resolved"})
    assert client.get("/stats").json == {"Resolved": 1}

def test_unknown_ticket(client):
    assert client.patch("/tickets/99", json={"status": "Open"}).status_code == 404

def test_overdue_follows_rule(client):
    add(client)
    run("UPDATE tickets SET created_at = datetime('now', '-5 hours')")
    assert client.get("/tickets").json[0]["overdue"] is True
    client.patch("/rules/High", json={"sla_hours": 8})
    assert client.get("/tickets").json[0]["overdue"] is False

@pytest.mark.parametrize("body", [None, [1], {"title": None, "priority": "High"},
                                  {"title": 123, "priority": "High"}])
def test_bad_ticket_title_rejected(client, body):
    assert client.post("/tickets", json=body).status_code == 400

@pytest.mark.parametrize("path", ["/tickets/1", "/rules/High"])
def test_patch_rejects_non_object_json(client, path):
    add(client)
    assert client.patch(path, json=[1]).status_code == 400

def test_repeated_resolution_preserves_resolved_at(client):
    add(client)
    run("UPDATE tickets SET resolved_at = datetime('now', '-2 hours') WHERE id = 1")
    before, _, _ = run("SELECT resolved_at FROM tickets WHERE id = 1")
    client.patch("/tickets/1", json={"status": "Resolved"})
    first, _, _ = run("SELECT resolved_at FROM tickets WHERE id = 1")
    client.patch("/tickets/1", json={"status": "Resolved"})
    second, _, _ = run("SELECT resolved_at FROM tickets WHERE id = 1")
    assert first == before
    assert second == before
