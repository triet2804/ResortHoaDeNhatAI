from flask import Blueprint
from flask import render_template
from db import get_connection

dashboard_bp = Blueprint(
    "dashboard",
    __name__
)

@dashboard_bp.route("/admin/dashboard")
def dashboard():

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT COUNT(*) total_room
            FROM phong
        """)
        total_room = cursor.fetchone()

        cursor.execute("""
            SELECT COUNT(*) total_customer
            FROM khachhang
        """)
        total_customer = cursor.fetchone()

        cursor.execute("""
            SELECT COUNT(*) total_booking
            FROM datphong
        """)
        total_booking = cursor.fetchone()

        cursor.execute("""
            SELECT IFNULL(SUM(tongtien),0) revenue
            FROM datphong
        """)
        revenue = cursor.fetchone()

    conn.close()

    return render_template(
        "admin/dashboard.html",
        total_room=total_room,
        total_customer=total_customer,
        total_booking=total_booking,
        revenue=revenue
    )