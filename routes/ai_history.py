from flask import Blueprint
from flask import render_template

from db import get_connection

history_bp = Blueprint(
    "history",
    __name__
)

@history_bp.route("/ai/history")
def ai_history():

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT *
            FROM ai_prediction
            ORDER BY id DESC
        """)

        history = cursor.fetchall()

    conn.close()

    return render_template(
        "admin/ai_history.html",
        history=history
    )