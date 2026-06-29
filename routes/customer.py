from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import session
from flask import flash

from datetime import datetime

from db import get_connection

customer_bp = Blueprint(
    "customer",
    __name__
)

# ==========================
# DANH SÁCH PHÒNG
# ==========================

@customer_bp.route("/customer/rooms")
def customer_rooms():

    # CHƯA ĐĂNG NHẬP
    if "customer_id" not in session:

        flash("Vui lòng đăng nhập trước")

        return redirect("/login")

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT *
            FROM phong
            WHERE trangthai='Trong'
        """)

        rooms = cursor.fetchall()

    conn.close()

    return render_template(
        "customer/room_list.html",
        rooms=rooms
    )

# ==========================
# ĐẶT PHÒNG
# ==========================

@customer_bp.route(
    "/book/<int:id>",
    methods=["GET", "POST"]
)
def book_room(id):

    # Kiểm tra đăng nhập
    if "customer_id" not in session:
        flash("Vui lòng đăng nhập trước")
        return redirect("/login")

    conn = get_connection()

    if request.method == "POST":

        ngaynhan = request.form["ngaynhan"]
        ngaytra = request.form["ngaytra"]
        songuoi = request.form["songuoi"]

        # Tạm thời test khi chưa có đăng nhập
        makh = session["customer_id"]

        date_in = datetime.strptime(
            ngaynhan,
            "%Y-%m-%d"
        )

        date_out = datetime.strptime(
            ngaytra,
            "%Y-%m-%d"
        )

        so_ngay = (
            date_out - date_in
        ).days
        if so_ngay <= 0:
           flash("Ngày trả phải lớn hơn ngày nhận")
           conn.close()
           return redirect(f"/book/{id}")

        with conn.cursor() as cursor:

            cursor.execute(
                """
                SELECT gia
                FROM phong
                WHERE maphong=%s
                """,
                (id,)
            )

            room = cursor.fetchone()
            if not room:
               flash("Không tìm thấy phòng")
               conn.close()
               return redirect("/customer/rooms")

            tongtien = (
                so_ngay *
                float(room["gia"])
            )

            cursor.execute(
                """
                INSERT INTO datphong
                (
                    makh,
                    maphong,
                    ngaynhan,
                    ngaytra,
                    songuoi,
                    tongtien,
                    trangthai
                )
                VALUES
                (
                    %s,%s,%s,%s,%s,%s,%s
                )
                """,
                (
                    makh,
                    id,
                    ngaynhan,
                    ngaytra,
                    songuoi,
                    tongtien,
                    "ChoDuyet"
                )
            )

        conn.commit()
        conn.close()

        return redirect("/customer/rooms")

    with conn.cursor() as cursor:

        cursor.execute(
            """
            SELECT *
            FROM phong
            WHERE maphong=%s
            """,
            (id,)
        )

        room = cursor.fetchone()

    conn.close()

    return render_template(
        "customer/book_room.html",
        room=room
    )
@customer_bp.route("/customer/bookings")
def customer_bookings():

    if "customer_id" not in session:
        flash("Vui lòng đăng nhập")
        return redirect("/login")

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT d.*, p.tenphong, p.hinhanh
            FROM datphong d
            JOIN phong p ON d.maphong = p.maphong
            WHERE d.makh = %s
            ORDER BY d.madat DESC
        """, (session["customer_id"],))

        bookings = cursor.fetchall()

    conn.close()

    return render_template(
        "customer/bookings.html",
        bookings=bookings
    )