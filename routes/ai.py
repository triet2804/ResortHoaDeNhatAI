from flask import Blueprint
from flask import render_template

from db import get_connection
from ai.revenue_predict import predict_revenue

from ai.recommendation import recommend_room

ai_bp = Blueprint(
    "ai",
    __name__
)
@ai_bp.route("/ai/customer/<int:id>")
def customer_ai(id):

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT loaiphong
            FROM datphong
            WHERE makh=%s
        """,(id,))

        data = cursor.fetchall()

    conn.close()

    history = []

    for item in data:

        history.append(
            item["loaiphong"]
        )

    suggestion = recommend_room(
        history
    )

    return render_template(
        "admin/ai_result.html",
        suggestion=suggestion
    )
@ai_bp.route("/ai/revenue")
def revenue_ai():

    prediction = predict_revenue()

    return render_template(
        "admin/revenue_ai.html",
        prediction=prediction
    )