from datetime import datetime, date
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db

class User(UserMixin, db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)

    # roles: admin_principal, admin_hod, staff, student
    role = db.Column(db.String(30), nullable=False)

    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    staff_profile = db.relationship("Staff", uselist=False, backref="user")
    student_profile = db.relationship("Student", uselist=False, backref="user")

    def set_password(self, pw: str):
        self.password_hash = generate_password_hash(pw)

    def check_password(self, pw: str) -> bool:
        return check_password_hash(self.password_hash, pw)


class Staff(db.Model):
    __tablename__ = "staffs"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    staff_name = db.Column(db.String(120), nullable=False)
    staff_code = db.Column(db.String(50), unique=True, nullable=False)
    dept = db.Column(db.String(60), nullable=False)
    phone = db.Column(db.String(30))
    hourly_rate = db.Column(db.Float, default=0.0)

    # for insightface embedding storage (bytes)
    face_encoding = db.Column(db.LargeBinary)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Student(db.Model):
    __tablename__ = "students"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    name = db.Column(db.String(120), nullable=False)
    reg_no = db.Column(db.String(60), unique=True, nullable=False)

    dept = db.Column(db.String(60), nullable=False)
    sec = db.Column(db.String(10), nullable=False)
    mentor = db.Column(db.String(120))

    email = db.Column(db.String(255), nullable=False)
    parent_email = db.Column(db.String(255), nullable=False)

    address = db.Column(db.Text)
    blood_group = db.Column(db.String(10))
    gender = db.Column(db.String(20))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class AdminNotification(db.Model):
    __tablename__ = "admin_notifications"
    id = db.Column(db.Integer, primary_key=True)
    message = db.Column(db.Text, nullable=False)
    level = db.Column(db.String(20), default="info")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_read = db.Column(db.Boolean, default=False)


class StaffInOut(db.Model):
    __tablename__ = "staff_inout"
    id = db.Column(db.Integer, primary_key=True)
    staff_id = db.Column(db.Integer, db.ForeignKey("staffs.id"), nullable=False)

    punch_date = db.Column(db.Date, default=date.today, nullable=False)
    in_time = db.Column(db.DateTime)
    out_time = db.Column(db.DateTime)

    staff = db.relationship("Staff", backref="inout_logs")

    def worked_hours(self) -> float:
        if self.in_time and self.out_time:
            delta = self.out_time - self.in_time
            return round(delta.total_seconds() / 3600.0, 2)
        return 0.0


class StudentAttendance(db.Model):
    __tablename__ = "student_attendance"
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)

    att_date = db.Column(db.Date, default=date.today, nullable=False)
    status = db.Column(db.String(10), nullable=False)  # Present/Absent

    marked_by_staff_id = db.Column(db.Integer, db.ForeignKey("staffs.id"))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    student = db.relationship("Student", backref="attendance_logs")


class IAMarks(db.Model):
    __tablename__ = "ia_marks"
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)

    sub1 = db.Column(db.Integer, default=0)
    sub2 = db.Column(db.Integer, default=0)
    sub3 = db.Column(db.Integer, default=0)
    sub4 = db.Column(db.Integer, default=0)
    sub5 = db.Column(db.Integer, default=0)

    exam_name = db.Column(db.String(50), default="IA-1")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    student = db.relationship("Student", backref="ia_marks")
class StaffAllocation(db.Model):
    __tablename__ = "staff_allocation"
    id = db.Column(db.Integer, primary_key=True)

    date_ = db.Column(db.Date, nullable=False)

    from_staff_id = db.Column(db.Integer, db.ForeignKey("staffs.id"), nullable=False)
    to_staff_id = db.Column(db.Integer, db.ForeignKey("staffs.id"), nullable=False)

    class_dept = db.Column(db.String(60), nullable=False)
    class_sec = db.Column(db.String(10), nullable=False)

    hour_slot = db.Column(db.String(20), nullable=False)  # H1..H8
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    from_staff = db.relationship("Staff", foreign_keys=[from_staff_id])
    to_staff = db.relationship("Staff", foreign_keys=[to_staff_id])    