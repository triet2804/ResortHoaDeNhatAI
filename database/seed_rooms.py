import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from db import get_connection

conn = get_connection()

with conn.cursor() as cursor:

    cursor.execute("""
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
        'Villa VIP',
        'Villa',
        3500000,
        4,
        'Villa cao cap view bien',
        'villa.jpg',
        'Trong'
    )
    """)

conn.commit()
conn.close()

print("Them phong thanh cong")