import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from db import get_connection


def predict_revenue():

    # ==========================
    # LẤY DỮ LIỆU TỪ MYSQL
    # ==========================

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT thang, doanhthu
            FROM doanhthu
            ORDER BY thang
        """)

        rows = cursor.fetchall()

    conn.close()

    data = pd.DataFrame(rows)

    print(data)
    print(data.dtypes)

    # ==========================
    # VẼ BIỂU ĐỒ
    # ==========================

    plt.figure(figsize=(8, 4))

    plt.plot(
        data["thang"],
        data["doanhthu"],
        marker="o"
    )

    plt.title("Doanh Thu Resort")

    plt.xlabel("Tháng")

    plt.ylabel("Doanh Thu")

    plt.grid(True)

    BASE_DIR = os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )

    chart_folder = os.path.join(
        BASE_DIR,
        "static",
        "charts"
    )

    os.makedirs(
        chart_folder,
        exist_ok=True
    )

    chart_path = os.path.join(
        chart_folder,
        "revenue.png"
    )

    plt.savefig(chart_path)

    plt.close()

    # ==========================
    # AI DỰ ĐOÁN
    # ==========================

    X = data[["thang"]]

    y = data["doanhthu"]

    model = LinearRegression()

    model.fit(X, y)

    next_month = data["thang"].max() + 1

    prediction = int(
        model.predict([[next_month]])[0]
    )

    # ==========================
    # LƯU LỊCH SỬ DỰ ĐOÁN
    # ==========================

    conn = get_connection()

    with conn.cursor() as cursor:

        cursor.execute("""
            INSERT INTO ai_prediction
            (
                ngay_du_doan,
                doanhthu_du_doan
            )
            VALUES
            (
                NOW(),
                %s
            )
        """, (prediction,))

    conn.commit()
    conn.close()

    return prediction