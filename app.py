
from flask import Flask, redirect, url_for
from flask_login import current_user
from config import Config
from extensions import db, login_manager, mail
from models import User
from flask import jsonify
from flask_mail import Message
from extensions import mail
# blueprints
from blueprints.auth import auth_bp
from blueprints.admin import admin_bp
from blueprints.staff import staff_bp
from blueprints.student import student_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    import socket
    socket.setdefaulttimeout(20)
    socket.getaddrinfo = (lambda orig: (lambda *args, **kwargs: [ai for ai in orig(*args, **kwargs) if ai[0] == socket.AF_INET]))(socket.getaddrinfo)
    db.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)
    
    login_manager.login_view = "auth.login"

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(staff_bp)
    app.register_blueprint(student_bp)
    app.config["MAIL_TIMEOUT"] = 20
    app.config["MAIL_DEBUG"] = True
    print("MAIL_SERVER:", app.config["MAIL_SERVER"])
    print("MAIL_PORT:", app.config["MAIL_PORT"])
    print("MAIL_USE_TLS:", app.config["MAIL_USE_TLS"])
    print("MAIL_USE_SSL:", app.config["MAIL_USE_SSL"])
    @app.route("/test-mail")
    def test_mail():
        sender = app.config.get("MAIL_DEFAULT_SENDER") or app.config.get("MAIL_USERNAME")

        msg = Message(
            subject="Test Mail",
            sender=sender,
            recipients=["skibuitechnologies@gmail.com"],  # change if needed
            body="Test mail working ✅"
        )
        mail.send(msg)
        return jsonify(ok=True, message="Test mail sent")
    @app.route("/")
    def home():
        if not current_user.is_authenticated:
            return redirect(url_for("auth.login"))
        if current_user.role.startswith("admin"):
            return redirect(url_for("admin.dashboard"))
        if current_user.role == "staff":
            return redirect(url_for("staff.dashboard"))
        return redirect(url_for("student.dashboard"))

    # ✅ DB tables auto-create
    with app.app_context():
        db.create_all()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)