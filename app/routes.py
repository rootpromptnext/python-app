from flask import Blueprint, render_template, request
from app.db import get_db_connection
from app.config import Config
import os

main_routes = Blueprint("main", __name__)

@main_routes.route("/", methods=["GET", "POST"])
def index():
    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form.get("name")
        cursor.execute("INSERT INTO users (name) VALUES (%s)", (name,))
        conn.commit()

    cursor.execute("SELECT id, name FROM users")
    users = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "index.html",
        users=users,
        app_name=Config.APP_NAME,
        env=Config.APP_ENV
    )
