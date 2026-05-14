import pickle
import traceback
from functools import wraps

from flask import abort, current_app
from flask_login import current_user
from flask_mail import Message

from extensions import mail, db
from models import AdminNotification, StudentAttendance


def role_required(*roles):
    def deco(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not current_user.is_authenticated:
                abort(401)
            if current_user.role not in roles:
                abort(403)
            return fn(*args, **kwargs)
        return wrapper
    return deco


def add_admin_notification(msg: str, level: str = "info"):
    n = AdminNotification(message=msg, level=level)
    db.session.add(n)
    db.session.commit()


def send_absent_email(parent_email: str, student_name: str, reg_no: str, att_date):
    """
    Returns True/False. Prints error in console if fail.
    """
    try:
        # basic config sanity
        if not current_app.config.get("MAIL_SERVER"):
            print("[MAIL] MAIL_SERVER missing in .env/config")
            return False

        if not current_app.config.get("MAIL_USERNAME") or not current_app.config.get("MAIL_PASSWORD"):
            print("[MAIL] MAIL_USERNAME or MAIL_PASSWORD missing in .env/config")
            return False

        if not parent_email:
            print("[MAIL] parent_email is empty")
            return False

        subject = f"Attendance Alert: {student_name} ({reg_no}) Absent on {att_date}"
        body = (
            f"Dear Parent,\n\n"
            f"This is to inform you that your ward {student_name} (Reg No: {reg_no}) "
            f"was marked ABSENT on {att_date}.\n\n"
            f"Regards,\nCollege Attendance System"
        )

        msg = Message(
    subject=subject,
    sender=current_app.config.get("MAIL_DEFAULT_SENDER") or current_app.config.get("MAIL_USERNAME"),
    recipients=[parent_email],
    body=body
)
        mail.send(msg)

        print(f"[MAIL] Absent mail sent to: {parent_email}")
        return True

    except Exception as e:
        print("[MAIL] Failed to send mail:", str(e))
        traceback.print_exc()
        return False


def dump_encoding(arr) -> bytes:
    return pickle.dumps(arr)


def load_encoding(blob: bytes):
    return pickle.loads(blob) if blob else None


def calc_attendance_percent(student_id: int) -> float:
    total = StudentAttendance.query.filter_by(student_id=student_id).count()
    if total == 0:
        return 0.0
    present = StudentAttendance.query.filter_by(student_id=student_id, status="Present").count()
    return round((present / total) * 100.0, 2)