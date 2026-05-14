-- ============================================
-- College Portal Database SQL
-- MySQL / XAMPP Compatible
-- ============================================

CREATE DATABASE IF NOT EXISTS college_portal;
USE college_portal;

-- --------------------------------------------
-- 1. USERS TABLE
-- --------------------------------------------
DROP TABLE IF EXISTS users;
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    role VARCHAR(30) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- --------------------------------------------
-- 2. STAFFS TABLE
-- --------------------------------------------
DROP TABLE IF EXISTS staffs;
CREATE TABLE staffs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    staff_name VARCHAR(120) NOT NULL,
    staff_code VARCHAR(50) NOT NULL UNIQUE,
    dept VARCHAR(60) NOT NULL,
    phone VARCHAR(30),
    hourly_rate DECIMAL(10,2) DEFAULT 0.00,
    face_encoding LONGBLOB,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_staff_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- --------------------------------------------
-- 3. STUDENTS TABLE
-- --------------------------------------------
DROP TABLE IF EXISTS students;
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    name VARCHAR(120) NOT NULL,
    reg_no VARCHAR(60) NOT NULL UNIQUE,
    dept VARCHAR(60) NOT NULL,
    sec VARCHAR(10) NOT NULL,
    mentor VARCHAR(120),
    email VARCHAR(255) NOT NULL,
    parent_email VARCHAR(255) NOT NULL,
    address TEXT,
    blood_group VARCHAR(10),
    gender VARCHAR(20),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_student_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- --------------------------------------------
-- 4. ADMIN NOTIFICATIONS TABLE
-- --------------------------------------------
DROP TABLE IF EXISTS admin_notifications;
CREATE TABLE admin_notifications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    message TEXT NOT NULL,
    level VARCHAR(20) DEFAULT 'info',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    is_read TINYINT(1) DEFAULT 0
);

-- --------------------------------------------
-- 5. STAFF IN/OUT TABLE
-- --------------------------------------------
DROP TABLE IF EXISTS staff_inout;
CREATE TABLE staff_inout (
    id INT AUTO_INCREMENT PRIMARY KEY,
    staff_id INT NOT NULL,
    punch_date DATE NOT NULL,
    in_time DATETIME NULL,
    out_time DATETIME NULL,
    CONSTRAINT fk_inout_staff FOREIGN KEY (staff_id) REFERENCES staffs(id) ON DELETE CASCADE
);

-- --------------------------------------------
-- 6. STUDENT ATTENDANCE TABLE
-- --------------------------------------------
DROP TABLE IF EXISTS student_attendance;
CREATE TABLE student_attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    att_date DATE NOT NULL,
    status VARCHAR(10) NOT NULL,
    marked_by_staff_id INT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_att_student FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    CONSTRAINT fk_att_staff FOREIGN KEY (marked_by_staff_id) REFERENCES staffs(id) ON DELETE SET NULL
);

-- --------------------------------------------
-- 7. IA MARKS TABLE
-- --------------------------------------------
DROP TABLE IF EXISTS ia_marks;
CREATE TABLE ia_marks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    sub1 INT DEFAULT 0,
    sub2 INT DEFAULT 0,
    sub3 INT DEFAULT 0,
    sub4 INT DEFAULT 0,
    sub5 INT DEFAULT 0,
    exam_name VARCHAR(50) DEFAULT 'IA-1',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_marks_student FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);

-- --------------------------------------------
-- 8. STAFF ALLOCATION TABLE
-- --------------------------------------------
DROP TABLE IF EXISTS staff_allocation;
CREATE TABLE staff_allocation (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date_ DATE NOT NULL,
    from_staff_id INT NOT NULL,
    to_staff_id INT NOT NULL,
    class_dept VARCHAR(60) NOT NULL,
    class_sec VARCHAR(10) NOT NULL,
    hour_slot VARCHAR(20) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_alloc_from_staff FOREIGN KEY (from_staff_id) REFERENCES staffs(id) ON DELETE CASCADE,
    CONSTRAINT fk_alloc_to_staff FOREIGN KEY (to_staff_id) REFERENCES staffs(id) ON DELETE CASCADE
);

-- --------------------------------------------
-- INDEXES
-- --------------------------------------------
CREATE INDEX idx_users_role ON users(role);
CREATE INDEX idx_staffs_dept ON staffs(dept);
CREATE INDEX idx_students_dept_sec ON students(dept, sec);
CREATE INDEX idx_staff_inout_date ON staff_inout(punch_date);
CREATE INDEX idx_student_att_date ON student_attendance(att_date);
CREATE INDEX idx_alloc_date ON staff_allocation(date_);

-- --------------------------------------------
-- SAMPLE ADMIN USER
-- password: admin123
-- Note: Replace hash if using Werkzeug-generated hash in app
-- --------------------------------------------
INSERT INTO users (role, email, password_hash)
VALUES 
('admin_principal', 'admin@college.com', 'pbkdf2:sha256:600000$demo$demo_hash_replace_from_flask');

-- --------------------------------------------
-- OPTIONAL SAMPLE STAFF USER
-- --------------------------------------------
INSERT INTO users (role, email, password_hash)
VALUES
('staff', 'staff1@college.com', 'pbkdf2:sha256:600000$demo$demo_hash_replace_from_flask');

INSERT INTO staffs (user_id, staff_name, staff_code, dept, phone, hourly_rate)
VALUES
(2, 'Karna', '101', 'BCA', '9876543210', 150.00);

-- --------------------------------------------
-- OPTIONAL SAMPLE STUDENT USER
-- --------------------------------------------
INSERT INTO users (role, email, password_hash)
VALUES
('student', 'student1@college.com', 'pbkdf2:sha256:600000$demo$demo_hash_replace_from_flask');

INSERT INTO students (
    user_id, name, reg_no, dept, sec, mentor, email, parent_email, address, blood_group, gender
) VALUES (
    3, 'Riyaf Ali', '421121102103', 'BCA', 'A', 'Karna', 'student1@college.com',
    'parent1@gmail.com', 'Chennai', 'O+', 'Male'
);