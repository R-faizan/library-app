import os, sys, tempfile
os.environ["SQLITE_PATH"] = os.path.join(tempfile.mkdtemp(), "t.db")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))
from app import app

def test_add_list_delete():
    c = app.test_client()
    assert c.post("/api/books", json={"title": "T", "author": "A"}).status_code == 201
    book = c.get("/api/books").get_json()[0]
    assert book["title"] == "T"
    assert c.delete(f"/api/books/{book['id']}").status_code == 204

def test_validation():
    assert app.test_client().post("/api/books", json={}).status_code == 400
