# Create SQLite3 tables for the Student Information System

import sqlite3

# Connect to database
conn = sqlite3.connect("student_info_system.db")
cursor = conn.cursor()

# Create tables

# Admin table (pre-filled with username: admin, password: admin)
cursor.execute('''
CREATE TABLE IF NOT EXISTS admin (
    username TEXT PRIMARY KEY,
    password TEXT NOT NULL
)
''')

# Insert default admin credentials
cursor.execute("INSERT OR IGNORE INTO admin (username, password) VALUES (?, ?)", ("admin", "admin"))

# Student table
cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    student_id TEXT PRIMARY KEY,
    username TEXT,
    password TEXT,
    phone TEXT,
    email TEXT,
    gender TEXT,
    address TEXT,
    state TEXT,
    city TEXT,
    education TEXT,
    branch TEXT,
    year TEXT
)
''')

# Fees table
cursor.execute('''
CREATE TABLE IF NOT EXISTS fees (
    bill_no TEXT PRIMARY KEY,
    student_id TEXT,
    education TEXT,
    branch TEXT,
    year TEXT,
    total_fees REAL,
    paid_fees REAL,
    balance_fees REAL,
    paid_date_time TEXT,
    FOREIGN KEY (student_id) REFERENCES students (student_id)
)
''')

# Marks table
cursor.execute('''
CREATE TABLE IF NOT EXISTS marks (
    student_id TEXT,
    education TEXT,
    branch TEXT,
    year TEXT,
    total_marks INTEGER,
    student_marks INTEGER,
    percentage REAL,
    FOREIGN KEY (student_id) REFERENCES students (student_id)
)
''')

# Attendance table
cursor.execute('''
CREATE TABLE IF NOT EXISTS attendance (
    student_id TEXT,
    education TEXT,
    branch TEXT,
    year TEXT,
    month_year TEXT,
    year_int TEXT,
    total_days INTEGER,
    present_days INTEGER,
    percentage REAL,
    FOREIGN KEY (student_id) REFERENCES students (student_id)
)
''')
  

# Commit and close
conn.commit()
conn.close()
