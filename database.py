import sqlite3
from datetime import datetime
import json

DB_NAME = "attendance.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Bảng lưu thông tin người dùng và vector khuôn mặt (128 số)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            face_encoding TEXT NOT NULL
        )
    """)

    # Bảng lưu lịch sử điểm danh
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            name TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (student_id) REFERENCES users (student_id)
        )
    """)

    conn.commit()
    conn.close()

def add_user(student_id, name, face_encoding):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # Chuyển mảng numpy (128 số) sang chuỗi JSON để lưu vào SQLite
    encoding_str = json.dumps(list(face_encoding))
    try:
        cursor.execute(
            "INSERT INTO users (student_id, name, face_encoding) VALUES (?, ?, ?)",
            (student_id, name, encoding_str)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False # Trùng MSSV
    finally:
        conn.close()

def get_all_users():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT student_id, name, face_encoding FROM users")
    rows = cursor.fetchall()
    conn.close()

    users = []
    for student_id, name, encoding_str in rows:
        users.append((student_id, name, json.loads(encoding_str)))
    return users

def mark_attendance(student_id, name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO attendance (student_id, name, timestamp) VALUES (?, ?, ?)",
        (student_id, name, now)
    )
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Da tao file database attendance.db thanh cong!")