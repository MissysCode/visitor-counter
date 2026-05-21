from flask import jsonify, request, current_app, g
from flask_cors import CORS
import sqlite3

def _allowed_origins(app):
    allowed = app.config.get("CORS_ALLOWED", [])
    if isinstance(allowed, str):
        allowed = [o.strip() for o in allowed.split(",") if o.strip()]
    return allowed

def _log_visit(conn):
    ip = request.remote_addr
    user_agent = request.headers.get("User-Agent")
    conn.execute(
        "INSERT INTO visits (ip, user_agent) VALUES (?, ?)",
        (ip, user_agent)
    )

def _increment_counter(conn):
    conn.execute(
        "UPDATE counter SET visits = visits + 1 WHERE id = 1"
    )

def _get_visit_count(conn):
    row = conn.execute(
        "SELECT visits FROM counter WHERE id = 1"
    ).fetchone()
    
    if row:
        return row[0]
    return 0

def register_routes(app):
    # Attach CORS to allowed endpoints
    CORS(app, resources={
        r"/visitor-count": {
            "origins": _allowed_origins(app),
        }
    })

    @app.get("/visitor-count")
    def count_visits():
        conn = get_db()

        _increment_counter(conn)
        _log_visit(conn)
        conn.commit()

        count = _get_visit_count(conn)
        return jsonify({"visits": count})

def get_db():
    if "db" not in g:
        db_file = current_app.config.get("VISITS_DB", "visits.db")
        g.db = sqlite3.connect(db_file)
    return g.db

def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()

def init_db(app):
    with app.app_context():
        conn = get_db()
        conn.execute("""
            CREATE TABLE IF NOT EXISTS counter (
                id INTEGER PRIMARY KEY,
                visits INTEGER NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS visits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                ip TEXT,
                user_agent TEXT
            )
        """)
        conn.execute("INSERT OR IGNORE INTO counter (id, visits) VALUES (1, 0)")
        conn.commit()
