"""Library Book Manager REST API. MySQL if DB_HOST is set, else SQLite (for tests)."""
import os, socket, sqlite3, time
from flask import Flask, jsonify, request

app = Flask(__name__)
DB_HOST = os.getenv("DB_HOST")

def get_conn():
    if DB_HOST:
        import pymysql
        return pymysql.connect(host=DB_HOST, user=os.getenv("DB_USER"), password=os.getenv("DB_PASSWORD"),
                               database=os.getenv("DB_NAME"), autocommit=True, connect_timeout=5)
    conn = sqlite3.connect(os.getenv("SQLITE_PATH", "library.db"))
    conn.isolation_level = None
    return conn

def query(sql, params=()):
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute(sql.replace("?", "%s") if DB_HOST else sql, params)
        return cur.fetchall()
    finally:
        conn.close()

def init_db():
    auto = "INT AUTO_INCREMENT PRIMARY KEY" if DB_HOST else "INTEGER PRIMARY KEY AUTOINCREMENT"
    for _ in range(30):
        try:
            query(f"CREATE TABLE IF NOT EXISTS books (id {auto}, title VARCHAR(200) NOT NULL, author VARCHAR(120) NOT NULL)")
            return
        except Exception as exc:
            app.logger.warning("DB not ready: %s", exc)
            time.sleep(3)
    raise RuntimeError("Database unreachable")

@app.get("/api/books")
def list_books():
    rows = query("SELECT id, title, author FROM books ORDER BY id DESC")
    return jsonify([{"id": r[0], "title": r[1], "author": r[2]} for r in rows])

@app.post("/api/books")
def add_book():
    data = request.get_json(silent=True) or {}
    title, author = str(data.get("title", "")).strip(), str(data.get("author", "")).strip()
    if not title or not author:
        return jsonify(error="title and author required"), 400
    query("INSERT INTO books (title, author) VALUES (?, ?)", (title, author))
    return jsonify(status="created"), 201

@app.delete("/api/books/<int:book_id>")
def delete_book(book_id):
    query("DELETE FROM books WHERE id = ?", (book_id,))
    return "", 204

@app.get("/api/info")
def info():
    return jsonify(container=socket.gethostname(), database="MySQL" if DB_HOST else "SQLite")

@app.get("/health")
def health():
    try:
        query("SELECT 1")
        return jsonify(status="healthy")
    except Exception as exc:
        return jsonify(status="unhealthy", error=str(exc)), 503

init_db()
