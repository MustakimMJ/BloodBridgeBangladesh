import hashlib
import os
import sqlite3
from pathlib import Path

import pymysql

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "bloodbridge.db"


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


class SQLiteCursor:
    def __init__(self, conn: sqlite3.Connection):
        self._conn = conn
        self._cursor = conn.cursor()

    def execute(self, query, params=None):
        q = query.replace("%s", "?")
        self._cursor.execute(q, params or ())
        return self

    def fetchone(self):
        row = self._cursor.fetchone()
        if row is None:
            return None
        return dict(row)

    def fetchall(self):
        return [dict(row) for row in self._cursor.fetchall()]

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False


class SQLiteConnection:
    def __init__(self, conn: sqlite3.Connection):
        self._conn = conn

    def cursor(self):
        return SQLiteCursor(self._conn)

    def commit(self):
        self._conn.commit()

    def close(self):
        self._conn.close()


def _use_sqlite() -> bool:
    engine = os.getenv("DB_ENGINE", "sqlite").lower()
    if engine == "mysql":
        return False
    if engine == "sqlite":
        return True
    return not os.getenv("DB_HOST")


def init_sqlite_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            password TEXT NOT NULL,
            blood_group TEXT,
            gender TEXT,
            date_of_birth TEXT,
            division TEXT,
            district TEXT,
            upazila TEXT,
            address TEXT,
            availability INTEGER DEFAULT 1,
            last_donation TEXT,
            total_donations INTEGER DEFAULT 0,
            lives_saved INTEGER DEFAULT 0,
            profile_picture TEXT,
            user_type TEXT DEFAULT 'donor',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS emergency_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            patient_name TEXT,
            blood_group TEXT,
            hospital TEXT,
            division TEXT,
            district TEXT,
            upazila TEXT,
            required_date TEXT,
            units_required INTEGER,
            emergency_level TEXT,
            phone TEXT,
            description TEXT,
            status TEXT DEFAULT 'active',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        );

        CREATE TABLE IF NOT EXISTS donations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            donor_id INTEGER NOT NULL,
            hospital_id INTEGER,
            blood_group TEXT,
            units INTEGER,
            donation_date TEXT,
            status TEXT DEFAULT 'completed',
            certificate_url TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (donor_id) REFERENCES users(id)
        );

        CREATE TABLE IF NOT EXISTS hospitals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            emergency_number TEXT,
            division TEXT,
            district TEXT,
            upazila TEXT,
            address TEXT,
            blood_bank_available INTEGER DEFAULT 1,
            user_id INTEGER,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS blood_stock (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hospital_id INTEGER NOT NULL,
            blood_group TEXT,
            available_units INTEGER,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (hospital_id) REFERENCES hospitals(id)
        );

        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT,
            message TEXT,
            type TEXT,
            read_status INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        );
        """
    )

    cur.execute("SELECT COUNT(*) AS c FROM users")
    if cur.fetchone()[0] > 0:
        conn.close()
        return

    pwd = hash_password("password123")
    users = [
        (
            "Admin User",
            "admin@bloodbridge.com",
            "01700000000",
            pwd,
            "O+",
            "Male",
            "1990-01-01",
            "Dhaka",
            "Dhaka",
            "Mirpur",
            None,
            1,
            None,
            0,
            0,
            "admin",
        ),
        (
            "John Donor",
            "john@example.com",
            "01701234567",
            pwd,
            "O+",
            "Male",
            "1995-05-15",
            "Dhaka",
            "Dhaka",
            "Mirpur",
            None,
            1,
            "2024-06-01",
            12,
            36,
            "donor",
        ),
        (
            "Sarah Ahmed",
            "sarah@example.com",
            "01702345678",
            pwd,
            "A+",
            "Female",
            "1998-03-20",
            "Dhaka",
            "Narayanganj",
            "Savar",
            None,
            1,
            "2024-05-10",
            8,
            24,
            "donor",
        ),
        (
            "Karim Hassan",
            "karim@example.com",
            "01703456789",
            pwd,
            "B+",
            "Male",
            "1992-08-12",
            "Chittagong",
            "Chittagong",
            "Panchlaish",
            None,
            1,
            None,
            3,
            9,
            "donor",
        ),
    ]
    cur.executemany(
        """
        INSERT INTO users (
            full_name, email, phone, password, blood_group, gender, date_of_birth,
            division, district, upazila, address, availability, last_donation,
            total_donations, lives_saved, user_type
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        users,
    )

    hospitals = [
        (
            "Dhaka Medical College Hospital",
            "9666701",
            "Dhaka",
            "Dhaka",
            "Mirpur",
            "5 Secretariat Road, Dhaka",
            1,
        ),
        (
            "Square Hospital",
            "8811111",
            "Dhaka",
            "Dhaka",
            "Panthapath",
            "17 Bir Uttam A. K. Khandakar Road",
            1,
        ),
        (
            "Bangladesh Medical College Hospital",
            "5510043",
            "Dhaka",
            "Dhaka",
            "Dhanmondi",
            "Unit Road, Dhanmondi",
            1,
        ),
    ]
    cur.executemany(
        """
        INSERT INTO hospitals (
            name, emergency_number, division, district, upazila, address, blood_bank_available
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        hospitals,
    )

    stock = [
        (1, "O+", 45),
        (1, "A+", 32),
        (1, "B+", 28),
        (1, "AB+", 15),
        (2, "O+", 38),
        (2, "A+", 25),
        (2, "B+", 20),
        (2, "AB+", 12),
        (3, "O+", 42),
        (3, "A+", 30),
        (3, "B+", 25),
        (3, "AB+", 18),
    ]
    cur.executemany(
        "INSERT INTO blood_stock (hospital_id, blood_group, available_units) VALUES (?, ?, ?)",
        stock,
    )

    emergencies = [
        (
            2,
            "Rahim Uddin",
            "O+",
            "Dhaka Medical College Hospital",
            "Dhaka",
            "Dhaka",
            "Mirpur",
            "2026-07-30",
            2,
            "critical",
            "01701234567",
            "Urgent surgery patient",
        ),
        (
            2,
            "Fatima Begum",
            "A+",
            "Square Hospital",
            "Dhaka",
            "Dhaka",
            "Panthapath",
            "2026-07-29",
            1,
            "high",
            "01709876543",
            "Postpartum hemorrhage",
        ),
    ]
    cur.executemany(
        """
        INSERT INTO emergency_requests (
            user_id, patient_name, blood_group, hospital, division, district, upazila,
            required_date, units_required, emergency_level, phone, description, status
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'active')
        """,
        emergencies,
    )

    conn.commit()
    conn.close()


def ensure_database():
    if _use_sqlite():
        init_sqlite_db()


def get_db_connection():
    ensure_database()
    if _use_sqlite():
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return SQLiteConnection(conn)

    try:
        return pymysql.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "bloodbridge"),
            charset="utf8mb4",
            cursorclass=pymysql.cursors.DictCursor,
        )
    except Exception as e:
        print(f"Database connection error: {e}")
        return None
