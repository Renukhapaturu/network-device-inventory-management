import tempfile
import pytest
import database
from app import app

@pytest.fixture
def client(monkeypatch):
    folder = tempfile.TemporaryDirectory()
    monkeypatch.setattr(database, "DATABASE_PATH", database.Path(folder.name) / "test.db")
    database.init_db()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
    folder.cleanup()

def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Core-Router-01" in response.data

def test_add_device(client):
    response = client.post("/add", data={
        "name": "Test-Router", "ip_address": "10.0.0.1",
        "device_type": "Router", "location": "Lab", "status": "Active"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Test-Router" in response.data

def test_delete_device(client):
    client.post("/add", data={
        "name": "Delete-Me", "ip_address": "10.0.0.2",
        "device_type": "Switch", "location": "Lab", "status": "Active"
    })
    with database.get_connection() as conn:
        row = conn.execute("SELECT id FROM devices WHERE name='Delete-Me'").fetchone()
    response = client.post(f"/delete/{row['id']}", follow_redirects=True)
    assert response.status_code == 200
    assert b"Delete-Me" not in response.data
