import os, sys
from flask import Flask
from .config import DevelopmentConfig, ProductionConfig
from .routes import register_routes, init_db, close_db

# returns the config based on environment
def _get_config():
    env = os.environ.get("MISSYCODES_ENV")
    if not env:
        print("ERROR: Set MISSYCODES_ENV=development or production", file=sys.stderr)
        sys.exit(2)
    env = env.strip().lower()
    if env not in {"development","production"}:
        print(f"ERROR: Invalid MISSYCODES_ENV={env}", file=sys.stderr)
        sys.exit(2)
        
    if env == "production":
        return ProductionConfig
    return DevelopmentConfig

def create_app():
    app = Flask(__name__)
    app.config.from_object(_get_config())
    register_routes(app)

    #make sure db schema exists
    init_db(app)

    app.teardown_appcontext(close_db)

    return app
