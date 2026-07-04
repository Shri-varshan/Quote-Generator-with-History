from flask import Flask, jsonify, render_template
import sqlite3
import os
import requests
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "quotes.db")

app = Flask(__name__, static_folder="static", template_folder="templates")

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS quotes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    author TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    os.makedirs(BASE_DIR, exist_ok=True)
    conn = get_db_connection()
    conn.execute(CREATE_TABLE_SQL)
    conn.commit()
    conn.close()


@app.before_first_request
def setup_database():
    init_db()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/quote", methods=["GET"])
def fetch_random_quote():
    try:
        response = requests.get("https://api.quotable.io/random", timeout=6)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException:
        return jsonify({"error": "Unable to fetch quote from external API."}), 502

    content = data.get("content", "").strip()
    author = data.get("author", "Unknown").strip() or "Unknown"
    if not content:
        return jsonify({"error": "External API returned invalid quote data."}), 502

    created_at = datetime.utcnow().isoformat() + "Z"
    conn = get_db_connection()
    cursor = conn.execute(
        "INSERT INTO quotes (content, author, created_at) VALUES (?, ?, ?)",
        (content, author, created_at),
    )
    conn.commit()
    quote_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "id": quote_id,
        "content": content,
        "author": author,
        "created_at": created_at,
    })


@app.route("/api/history", methods=["GET"])
def quote_history():
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT id, content, author, created_at FROM quotes ORDER BY id DESC"
    ).fetchall()
    conn.close()

    history = [
        {
            "id": row["id"],
            "content": row["content"],
            "author": row["author"],
            "created_at": row["created_at"],
        }
        for row in rows
    ]
    return jsonify(history)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5003, debug=True)
