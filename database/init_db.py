import sys
import os
import pymysql

# Cho phép import file config.py từ thư mục gốc
sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from config import *

conn = pymysql.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD
)

cursor = conn.cursor()

# Tạo Database
cursor.execute("""
CREATE DATABASE IF NOT EXISTS resort_ai
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci
""")

cursor.execute("USE resort_ai")

# ==========================
# ADMIN
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS admin(
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    password VARCHAR(255)
)
""")

# ==========================
# KHACH HANG
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS khachhang(
    makh INT AUTO_INCREMENT PRIMARY KEY,
    hoten VARCHAR(100),
    sdt VARCHAR(20),
    email VARCHAR(100) UNIQUE,
    matkhau VARCHAR(255)
)
""")

# ==========================
# PHONG
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS phong(
    maphong INT AUTO_INCREMENT PRIMARY KEY,
    tenphong VARCHAR(100),
    loaiphong VARCHAR(50),
    gia DECIMAL(12,2),
    succhua INT,
    mota TEXT,
    hinhanh VARCHAR(255),
    trangthai VARCHAR(20)
)
""")

# ==========================
# DAT PHONG
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS datphong(
    madat INT AUTO_INCREMENT PRIMARY KEY,
    makh INT,
    maphong INT,
               
    loaiphong VARCHAR(50),
                          
    ngaynhan DATE,
    ngaytra DATE,
    songuoi INT,
    tongtien DECIMAL(12,2),
    trangthai VARCHAR(50),

    FOREIGN KEY(makh)
    REFERENCES khachhang(makh),

    FOREIGN KEY(maphong)
    REFERENCES phong(maphong)
)
""")
# ==========================
# DOANH THU
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS doanhthu(
    id INT AUTO_INCREMENT PRIMARY KEY,
    thang INT,
    nam INT,
    doanhthu DECIMAL(15,2)
)
""")

conn.commit()

print("Tao database thanh cong")

conn.close()