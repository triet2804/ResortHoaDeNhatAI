from flask import Flask
from config import *
import os
from flask import render_template


app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "static/uploads"

app.secret_key = SECRET_KEY

from routes.auth import auth_bp
from routes.room import room_bp
from routes.customer import customer_bp
from routes.booking import booking_bp
from routes.dashboard import dashboard_bp
from routes.customer_admin import customer_admin_bp
from routes.ai import ai_bp
from routes.ai_history import history_bp

app.register_blueprint(auth_bp)
app.register_blueprint(room_bp)
app.register_blueprint(customer_bp)
app.register_blueprint(booking_bp)
app.register_blueprint(
    dashboard_bp
)
app.register_blueprint(
    customer_admin_bp
)
app.register_blueprint(ai_bp)
app.register_blueprint(history_bp)
@app.route("/")
def home():
    return render_template(
        "index.html"
    )

if __name__ == "__main__":
    app.run(debug=True)