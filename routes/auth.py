
from flask import Blueprint
from flask import (
    render_template,
    request,
    redirect,
    session,
    flash
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from db import get_connection

auth_bp = Blueprint("auth", __name__)


# ==========================
# ĐĂNG KÝ
# ==========================

@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        hoten = request.form["hoten"]
        username = request.form["username"]
        sdt = request.form["sdt"]
        email = request.form["email"]
        matkhau = request.form["matkhau"]

        conn = get_connection()

        with conn.cursor() as cursor:

            cursor.execute("""
                SELECT *
                FROM khachhang
                WHERE username=%s
                OR email=%s
            """, (username, email))

            check = cursor.fetchone()

            if check:

                flash("Tên đăng nhập hoặc Email đã tồn tại")

                conn.close()

                return redirect("/register")

            password_hash = generate_password_hash(matkhau)

            cursor.execute("""
                INSERT INTO khachhang
                (
                    hoten,
                    username,
                    sdt,
                    email,
                    matkhau
                )
                VALUES
                (
                    %s,
                    %s,
                    %s,
                    %s,
                    %s
                )
            """, (
                hoten,
                username,
                sdt,
                email,
                password_hash
            ))

        conn.commit()
        conn.close()

        flash("Đăng ký thành công")

        return redirect("/login")

    return render_template("auth/register.html")


# ==========================
# ĐĂNG NHẬP
# ==========================

@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        login_input = request.form["username"]
        password = request.form["password"]

        conn = get_connection()

        with conn.cursor() as cursor:

            # ===== ADMIN =====

            cursor.execute("""
                SELECT *
                FROM admin
                WHERE username=%s
            """, (login_input,))

            admin = cursor.fetchone()

            if admin:

                # Nếu Admin đã mã hóa mật khẩu
                if check_password_hash(admin["password"], password):

                    session["role"] = "admin"
                    session["admin_id"] = admin["id"]

                    conn.close()

                    return redirect("/admin/dashboard")

                # Nếu Admin còn lưu mật khẩu thường
                elif admin["password"] == password:

                    session["role"] = "admin"
                    session["admin_id"] = admin["id"]

                    conn.close()

                    return redirect("/admin/dashboard")
            # ===== KHÁCH HÀNG =====

            cursor.execute("""
                SELECT *
                FROM khachhang
                WHERE username=%s
                OR email=%s
            """, (
                login_input,
                login_input
            ))

            customer = cursor.fetchone()

            if customer:

                if check_password_hash(
                    customer["matkhau"],
                    password
                ):

                    session["role"] = "customer"

                    session["customer_id"] = customer["makh"]

                    session["customer_name"] = customer["hoten"]

                    conn.close()

                    return redirect("/customer")

        conn.close()

        flash("Sai tài khoản hoặc mật khẩu")

    return render_template("auth/login.html")


# ==========================
# ĐĂNG XUẤT
# ==========================

@auth_bp.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# ==========================
# ADMIN
# ==========================

@auth_bp.route("/admin")
def admin_dashboard():

    if session.get("role") != "admin":

        return redirect("/login")

    return redirect("/admin/dashboard")

# ==========================
# CUSTOMER
# ==========================

@auth_bp.route("/customer")
def customer_home():

    if session.get("role") != "customer":

        return redirect("/login")

    return render_template(
        "customer/dashboard.html"
    )