from flask import Blueprint
from flask import render_template
from flask import redirect
from datetime import datetime

from db import get_connection

booking_bp = Blueprint(
    "booking",
    __name__
)

@booking_bp.route("/admin/bookings")
def booking_list():

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT
                d.*,
                k.hoten,
                p.tenphong
            FROM datphong d

            JOIN khachhang k
            ON d.makh = k.makh

            JOIN phong p
            ON d.maphong = p.maphong

            ORDER BY d.madat DESC
        """)

        bookings = cursor.fetchall()

    conn.close()

    return render_template(
        "admin/booking_list.html",
        bookings=bookings
    )
@booking_bp.route(
    "/booking/approve/<int:id>"
)
def approve_booking(id):

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute(
            """
            UPDATE datphong
            SET trangthai='DaDuyet'
            WHERE madat=%s
            """,
            (id,)
        )

    conn.commit()
    conn.close()

    return redirect("/admin/bookings")
@booking_bp.route(
    "/booking/cancel/<int:id>"
)
def cancel_booking(id):

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute(
            """
            UPDATE datphong
            SET trangthai='DaHuy'
            WHERE madat=%s
            """,
            (id,)
        )

    conn.commit()
    conn.close()

    return redirect("/admin/bookings")
@booking_bp.route(
    "/booking/checkout/<int:id>"
)
def checkout_booking(id):

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT *
            FROM datphong
            WHERE madat=%s
        """, (id,))

        booking = cursor.fetchone()

        if not booking:

            conn.close()
            return redirect("/admin/bookings")

        # cập nhật đơn

        cursor.execute("""
            UPDATE datphong
            SET trangthai='DaTraPhong'
            WHERE madat=%s
        """, (id,))

        # cập nhật trạng thái phòng

        cursor.execute("""
            UPDATE phong
            SET trangthai='Trong'
            WHERE maphong=%s
        """, (booking["maphong"],))

        # ghi doanh thu

        thang = datetime.now().month
        nam = datetime.now().year

        cursor.execute("""
            SELECT *
            FROM doanhthu
            WHERE thang=%s
            AND nam=%s
        """, (thang, nam))

        row = cursor.fetchone()

        tongtien = booking["tongtien"]

        if row:

            cursor.execute("""
                UPDATE doanhthu
                SET doanhthu = doanhthu + %s
                WHERE id=%s
            """, (
                tongtien,
                row["id"]
            ))

        else:

            cursor.execute("""
                INSERT INTO doanhthu
                (
                    thang,
                    nam,
                    doanhthu
                )
                VALUES
                (
                    %s,%s,%s
                )
            """, (
                thang,
                nam,
                tongtien
            ))

    conn.commit()
    conn.close()

    return redirect("/admin/bookings")