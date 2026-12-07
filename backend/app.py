#!/usr/bin/env python3
import logging
import os
from pathlib import Path

from flask import Flask, session
from routes.upload_routes import upload_bp
from routes.image_routes import image_bp
from routes.auth_routes import auth_bp
from routes.admin_routes import admin_bp
from db.db_init import init_db

logging.basicConfig(level=logging.INFO)

frontend_dir = Path(__file__).resolve().parent.parent / "frontend"
app = Flask(
    __name__,
    template_folder=frontend_dir / "templates",
    static_folder=frontend_dir / "static",
)
init_db()
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or "change_this_for_prod_a_long_random_secret"


@app.context_processor
def inject_admin_status():
    admins = {
        username.strip().casefold()
        for username in os.environ.get("ADMIN_USERNAMES", "").split(",")
        if username.strip()
    }
    return {"is_admin": session.get("username", "").casefold() in admins}


app.register_blueprint(upload_bp)
app.register_blueprint(image_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)


if __name__ == "__main__":
    if os.name == "nt":
        from waitress import serve

        serve(app, host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
    else:
        app.run(
            host="0.0.0.0",
            port=int(os.environ.get("PORT", "5000")),
            debug=os.environ.get("FLASK_DEBUG", "0") == "1",
        )
