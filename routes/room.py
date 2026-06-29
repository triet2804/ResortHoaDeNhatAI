import os

from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import flash
from flask import current_app

from werkzeug.utils import secure_filename

from db import get_connection

room_bp = Blueprint(
    "room",
    __name__
)


# ==========================
# DANH SÁCH PHÒNG
# ==========================

@room_bp.route("/rooms")
def room_list():

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT *
            FROM phong
            ORDER BY maphong DESC
        """)

        rooms = cursor.fetchall()

    conn.close()

    return render_template(
        "admin/room_list.html",
        rooms=rooms
    )


# ==========================
# THÊM PHÒNG
# ==========================

@room_bp.route(
    "/room/add",
    methods=["GET", "POST"]
)
def add_room():

    if request.method == "POST":

        tenphong = request.form["tenphong"]
        loaiphong = request.form["loaiphong"]
        gia = request.form["gia"]
        succhua = request.form["succhua"]
        mota = request.form["mota"]

        image = request.files["hinhanh"]

        filename = ""

        if image and image.filename != "":

            filename = secure_filename(
                image.filename
            )

            image.save(
                os.path.join(
                    current_app.config["UPLOAD_FOLDER"],
                    filename
                )
            )

        conn = get_connection()

        with conn.cursor() as cursor:

            cursor.execute(
                """
                INSERT INTO phong
                (
                    tenphong,
                    loaiphong,
                    gia,
                    succhua,
                    mota,
                    hinhanh,
                    trangthai
                )
                VALUES
                (
                    %s,%s,%s,%s,%s,%s,%s
                )
                """,
                (
                    tenphong,
                    loaiphong,
                    gia,
                    succhua,
                    mota,
                    filename,
                    "Trong"
                )
            )

        conn.commit()
        conn.close()

        flash("Thêm phòng thành công")

        return redirect("/rooms")

    return render_template(
        "admin/room_add.html"
    )
# ==========================
# SỬA PHÒNG
# ==========================

@room_bp.route(
    "/room/edit/<int:id>",
    methods=["GET", "POST"]
)
def edit_room(id):

    conn = get_connection()

    if request.method == "POST":

        tenphong = request.form["tenphong"]
        loaiphong = request.form["loaiphong"]
        gia = request.form["gia"]
        succhua = request.form["succhua"]
        mota = request.form["mota"]
        trangthai = request.form["trangthai"]

        with conn.cursor() as cursor:

            cursor.execute(
                """
                UPDATE phong
                SET
                    tenphong=%s,
                    loaiphong=%s,
                    gia=%s,
                    succhua=%s,
                    mota=%s,
                    trangthai=%s
                WHERE maphong=%s
                """,
                (
                    tenphong,
                    loaiphong,
                    gia,
                    succhua,
                    mota,
                    trangthai,
                    id
                )
            )

        conn.commit()
        conn.close()

        flash("Cập nhật phòng thành công")

        return redirect("/rooms")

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
        "admin/room_edit.html",
        room=room
    )
# ==========================
# XÓA PHÒNG
# ==========================

@room_bp.route("/room/delete/<int:id>")
def delete_room(id):

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute(
            """
            DELETE FROM phong
            WHERE maphong=%s
            """,
            (id,)
        )

    conn.commit()
    conn.close()

    flash("Xóa phòng thành công")

    return redirect("/rooms")