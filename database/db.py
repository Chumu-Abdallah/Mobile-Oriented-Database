import sqlite3
import hashlib
import secrets
import math
from datetime import datetime, date

# database name / connection
DB_NAME = "student_management.db"

# codinates 
CHUO_LAT = -3.3869
CHUO_LON = 36.6830
RADIUS_MITA = 200

# hash password
def hash_password(password, salt=None):
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 200000).hex()
    return salt, digest

# database and all tables
class Database:
    def __init__(self, path=DB_NAME):
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self.create_tables()
        # demo data from the tables
        self.seed_demo_data()

    def create_tables(self):
        self.conn.executescript("""
        PRAGMA foreign_keys = ON;
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            reg_no TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            programme TEXT NOT NULL,
            department TEXT NOT NULL,
            academic_year TEXT NOT NULL,
            semester TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER UNIQUE NOT NULL,
            salt TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            FOREIGN KEY(student_id) REFERENCES students(id) ON DELETE CASCADE
        );
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_code TEXT NOT NULL,
            course_name TEXT NOT NULL,
            semester TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS student_courses (
            student_id INTEGER NOT NULL,
            course_id INTEGER NOT NULL,
            PRIMARY KEY(student_id, course_id),
            FOREIGN KEY(student_id) REFERENCES students(id),
            FOREIGN KEY(course_id) REFERENCES courses(id)
        );
        CREATE TABLE IF NOT EXISTS coursework (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            course_id INTEGER NOT NULL,
            assignment REAL DEFAULT 0,
            test REAL DEFAULT 0,
            practical REAL DEFAULT 0,
            total REAL DEFAULT 0,
            FOREIGN KEY(student_id) REFERENCES students(id),
            FOREIGN KEY(course_id) REFERENCES courses(id)
        );
        CREATE TABLE IF NOT EXISTS examinations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            exam_name TEXT NOT NULL,
            exam_number TEXT NOT NULL,
            exam_date TEXT NOT NULL,
            venue TEXT NOT NULL,
            FOREIGN KEY(student_id) REFERENCES students(id)
        );
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            course_id INTEGER NOT NULL,
            coursework REAL DEFAULT 0,
            exam_mark REAL DEFAULT 0,
            total REAL DEFAULT 0,
            grade TEXT NOT NULL,
            FOREIGN KEY(student_id) REFERENCES students(id),
            FOREIGN KEY(course_id) REFERENCES courses(id)
        );
        CREATE TABLE IF NOT EXISTS fee_structures (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            total_fee REAL NOT NULL,
            FOREIGN KEY(student_id) REFERENCES students(id)
        );
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            control_number TEXT UNIQUE NOT NULL,
            status TEXT NOT NULL DEFAULT 'PENDING',
            created_at TEXT NOT NULL,
            FOREIGN KEY(student_id) REFERENCES students(id)
        );
        CREATE TABLE IF NOT EXISTS timetable (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER NOT NULL,
            subject TEXT NOT NULL,
            lecturer TEXT,
            day TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            room TEXT,
            FOREIGN KEY (course_id) REFERENCES courses(id)
        );
        CREATE TABLE IF NOT EXISTS sign (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            timetable_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            sign_time TEXT NOT NULL,
            latitude REAL,
            longitude REAL,
            location_status TEXT,
            signature TEXT,
            FOREIGN KEY (student_id) REFERENCES students(id),
            FOREIGN KEY (timetable_id) REFERENCES timetable(id),
            UNIQUE (student_id, timetable_id, date)
        );
        """)
        self.conn.commit()
    
    def seed_demo_data(self):
        cur = self.conn.cursor()
        cur.execute("SELECT id FROM students WHERE reg_no=?", ("IA/BCS/2026/001",))
        if cur.fetchone():
            return
        cur.execute("""INSERT INTO students(reg_no,full_name,programme,department,academic_year,semester)
                       VALUES(?,?,?,?,?,?)""",
                    ("IA/BCS/2026/001", "Chumu", "Bachelor of Computer Science",
                     "Computer Science", "2026/2027", "Semester I"))
        sid = cur.lastrowid
        salt, digest = hash_password("student123")
        cur.execute("INSERT INTO users(student_id,salt,password_hash) VALUES(?,?,?)", (sid,salt,digest))
        course_data = [
            ("CS101", "Introduction to Programming", "Semester I"),
            ("CS102", "Database Systems", "Semester I"),
            ("CS103", "Computer Networks", "Semester I"),
        ]
        for code, name, sem in course_data:
            cur.execute("INSERT INTO courses(course_code,course_name,semester) VALUES(?,?,?)", (code,name,sem))
            cid = cur.lastrowid
            cur.execute("INSERT INTO student_courses(student_id,course_id) VALUES(?,?)", (sid,cid))
            cw = {"CS101": (16,18,8,42), "CS102": (15,17,8,40), "CS103": (14,16,7,37)}[code]
            cur.execute("""INSERT INTO coursework(student_id,course_id,assignment,test,practical,total)
                           VALUES(?,?,?,?,?,?)""", (sid,cid,*cw))
            exam = {"CS101": 48, "CS102": 45, "CS103": 43}[code]
            total = cw[3] + exam
            grade = "A" if total >= 80 else "B" if total >= 70 else "C" if total >= 60 else "D" if total >= 50 else "F"
            cur.execute("""INSERT INTO results(student_id,course_id,coursework,exam_mark,total,grade)
                           VALUES(?,?,?,?,?,?)""", (sid,cid,cw[3],exam,total,grade))
        cur.execute("""INSERT INTO examinations(student_id,exam_name,exam_number,exam_date,venue)
                       VALUES(?,?,?,?,?)""", (sid,"Semester I Examination","EX-2026-0001","2026-12-01","Main Examination Hall"))
        cur.execute("INSERT INTO fee_structures(student_id,total_fee) VALUES(?,?)", (sid,1500000))
        cur.execute("""INSERT INTO payments(student_id,amount,control_number,status,created_at)
                       VALUES(?,?,?,?,?)""", (sid,800000,"DEMO-PAID-0001","PAID",datetime.now().isoformat(timespec="minutes")))

        # TIMETABLE - MASOMO 3 YA DEMO TU, YA MWANAFUNZI HUYU
        def get_cid(code):
            return cur.execute("SELECT id FROM courses WHERE course_code=?", (code,)).fetchone()[0]
        timetable_seed = [
         # Introduction to Programming - CS101
            (get_cid("CS101"), "Introduction to Programming", "Kasika (Mr Kasika)", "Monday", "07:00", "08:50", "BUNDI LAB"),
            (get_cid("CS101"), "Introduction to Programming", "Kasika (Mr Kasika)", "Wednesday", "09:10", "10:20", "PG 18"),
            (get_cid("CS101"), "Introduction to Programming", "Kasika (Mr Kasika)", "Friday", "07:00", "08:00", "BUNDI LAB"),
            # Database Systems - CS102
            (get_cid("CS102"), "Database Systems", "Kiwango (Dr Thadei)", "Monday", "07:40", "08:50", "CH1 - B"),
            (get_cid("CS102"), "Database Systems", "Kasika (Mr Kasika)", "Tuesday", "07:00", "08:00", "LT 2"),
            (get_cid("CS102"), "Database Systems", "Kiwango (Dr Thadei)", "Thursday", "09:10", "10:20", "LT 2"),
            # Computer Networks - CS103
            (get_cid("CS103"), "Computer Networks", "David (Mr Abaran)", "Tuesday", "09:10", "10:20", "PG 18"),
            (get_cid("CS103"), "Computer Networks", "David (Mr Abaran)", "Wednesday", "15:10", "16:10", "CH7"),
            (get_cid("CS103"), "Computer Networks", "David (Mr Abaran)", "Friday", "09:10", "10:20", "PG 14"),
        ]
        for course_id, subject, lecturer, day, start, end, room in timetable_seed:
            cur.execute("INSERT INTO timetable (course_id, subject, lecturer, day, start_time, end_time, room) VALUES (?,?,?,?,?,?,?)",
            (course_id, subject, lecturer, day, start, end, room))   
        self.conn.commit()

    def authenticate(self, reg_no, password):
        row = self.conn.execute("""
            SELECT s.*, u.salt, u.password_hash FROM students s
            JOIN users u ON u.student_id=s.id WHERE s.reg_no=?
        """, (reg_no,)).fetchone()
        if not row:
            return None
        _, digest = hash_password(password, row["salt"])
        if secrets.compare_digest(digest, row["password_hash"]):
            return dict(row)
        return None

    def get_courses(self, sid):
        return self.conn.execute("""SELECT c.* FROM courses c JOIN student_courses sc
            ON sc.course_id=c.id WHERE sc.student_id=? ORDER BY c.course_code""", (sid,)).fetchall()

    def get_coursework(self, sid):
        return self.conn.execute("""SELECT c.course_code,c.course_name,w.assignment,w.test,w.practical,w.total
            FROM coursework w JOIN courses c ON c.id=w.course_id WHERE w.student_id=?""", (sid,)).fetchall()

    def get_exam(self, sid):
        return self.conn.execute("SELECT * FROM examinations WHERE student_id=?", (sid,)).fetchall()

    def get_results(self, sid):
        return self.conn.execute("""SELECT c.course_code,c.course_name,r.coursework,r.exam_mark,r.total,r.grade
            FROM results r JOIN courses c ON c.id=r.course_id WHERE r.student_id=?""", (sid,)).fetchall()

    def fee_summary(self, sid):
        total = self.conn.execute("SELECT COALESCE(SUM(total_fee),0) FROM fee_structures WHERE student_id=?", (sid,)).fetchone()[0]
        paid = self.conn.execute("SELECT COALESCE(SUM(amount),0) FROM payments WHERE student_id=? AND status='PAID'", (sid,)).fetchone()[0]
        return {"total": total, "paid": paid, "balance": max(total-paid,0)}

    def get_payments(self, sid):
        return self.conn.execute("SELECT * FROM payments WHERE student_id=? ORDER BY id DESC", (sid,)).fetchall()

    def create_payment(self, sid, amount):
        # Local demo reference only; not a valid bank/government control number.
        control = "LOCAL-" + secrets.token_hex(5).upper()
        cur = self.conn.cursor()
        cur.execute("""INSERT INTO payments(student_id,amount,control_number,status,created_at)
                       VALUES(?,?,?,?,?)""", (sid, amount, control, "PENDING", datetime.now().isoformat(timespec="minutes")))
        self.conn.commit()
        return cur.lastrowid, control


    # time table
    def get_timetable(self, student_id):
        return self.conn.execute("""
            SELECT t.*, c.course_code, c.course_name
            FROM timetable t
            JOIN courses c ON c.id = t.course_id
            JOIN student_courses sc ON sc.course_id = t.course_id
            WHERE sc.student_id = ?
            ORDER BY
                CASE t.day
                    WHEN 'Monday' THEN 1
                    WHEN 'Tuesday' THEN 2
                    WHEN 'Wednesday' THEN 3
                    WHEN 'Thursday' THEN 4
                    WHEN 'Friday' THEN 5
                    WHEN 'Saturday' THEN 6
                    WHEN 'Sunday' THEN 7
                    ELSE 8
                END,
                t.start_time
        """, (student_id,)).fetchall()
    
    # check if student have already sign
    def have_sign(self, student_id, timetable_id):
        row = self.conn.execute("""
            SELECT 1 FROM sign
            WHERE student_id = ?
              AND timetable_id = ?
              AND date = ?
            LIMIT 1
        """, (student_id, timetable_id, str(date.today()))).fetchone()
        return row is not None

     # Sign attendance for a lesson.
    def sign(self, student_id, timetable_id, latitude, longitude, signature):
        row = self.conn.execute(
            "SELECT * FROM timetable WHERE id=?", (timetable_id,)
        ).fetchone()
        if not row:
            return False, "lesson not found!"
        
        # If not enrolled
        enrolled = self.conn.execute("""
            SELECT 1 FROM student_courses
            WHERE student_id = ? AND course_id = ?
        """, (student_id, row["course_id"])).fetchone()
        if not enrolled:
            return False, "You are not registered for this lesson."

        
        # If have aread signed
        if self.have_sign(student_id, timetable_id):
            return False, "You have alread signed for this lesson"


        to_day = datetime.now().strftime("%A")
        atnow = datetime.now().strftime("%H:%M")
        if row["day"] != to_day:
            return False, f"This lesson is not today. This lesson is on{row['day']}"
        if not (row["start_time"] <= atnow <= row["end_time"]):
            return False, f"It is not time for this lesson. Lesson time is {row['start_time']} - {row['end_time']}"

        try:
            latitude = float(latitude)
            longitude = float(longitude)
            if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
                return False, "Invalid GPS coordinates."
        except (TypeError, ValueError):
            return False, "location is unavailable. Please enable location services."

        R = 6371000
        dlat = math.radians(latitude - CHUO_LAT)
        dlon = math.radians(longitude - CHUO_LON)
        a = math.sin(dlat/2)**2 + math.cos(math.radians(CHUO_LAT)) * math.cos(math.radians(latitude)) * math.sin(dlon/2)**2
        distance = 2 * R * math.asin(math.sqrt(a))
        if distance > RADIUS_MITA:
            return False, f"You are not at the school. Your distance is {int(distance)}m away"

        # if True
        try:
            self.conn.execute("""
                INSERT INTO sign (student_id, timetable_id, date, sign_time, latitude, longitude, location_status, signature)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (student_id, timetable_id, str(date.today()), atnow, latitude, longitude, "PRESENT", signature))
            self.conn.commit() 
            return True, "You have sign successfully!"
        
        except sqlite3.IntegrityError:
            # Handle duplicate attendance records clearly.
            self.conn.rollback()
            return False, "You have already signed for this lesson today."
        
        except sqlite3.Error as e:
            self.conn.rollback()
            return False, f"Signing failed: {e}"

    
    # CHANGE STUDENT PASSWORD
    def change_password(self, student_id, current_password, new_password):

        # Get the student's current password information
        row = self.conn.execute("""
            SELECT salt, password_hash
            FROM users
            WHERE student_id = ?
        """, (student_id,)).fetchone()
        # Check whether the student account exists
        if not row:
            return False, "Student account not found."
        # Verify the current password
        _, current_hash = hash_password(
            current_password,
            row["salt"]
        )
        # Reject the request if the current password is incorrect
        if not secrets.compare_digest(
            current_hash,
            row["password_hash"]
        ):
            return False, "Current password is incorrect."
        # Generate a new salt and hash for the new password
        new_salt, new_hash = hash_password(new_password)
        # Update the student's password in the database
        self.conn.execute("""
            UPDATE users
            SET salt = ?, password_hash = ?
            WHERE student_id = ?
        """, (new_salt, new_hash, student_id))
        # Save the password changes
        self.conn.commit()
        return True, "Password changed successfully."
            

    def close(self):
        self.conn.close()
