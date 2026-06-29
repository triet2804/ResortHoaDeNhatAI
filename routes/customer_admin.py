from flask import Blueprint
from flask import render_template

from db import get_connection

customer_admin_bp = Blueprint(
    "customer_admin",
    __name__
)

@customer_admin_bp.route(
    "/admin/customers"
)
def customer_list():

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT *
            FROM khachhang
            ORDER BY makh DESC
        """)

        customers = cursor.fetchall()

    conn.close()

    return render_template(
        "admin/customer_list.html",
        customers=customers
    )