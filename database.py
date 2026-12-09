
import sqlite3

connection = sqlite3.connect("work_pulse.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    firstname TEXT,
    lastname TEXT,
    age INTEGER,
    employee_id TEXT UNIQUE,
    jobtitle TEXT
)
""")

connection.commit()

cursor.execute("PRAGMA table_info(employees)")
columns = [column[1] for column in cursor.fetchall()]

if "is_active" not in columns:
    cursor.execute("""
    ALTER TABLE employees
    ADD COLUMN is_active INTEGER NOT NULL DEFAULT 1
    """)

connection.commit()


def add_employee(firstname, lastname, age, employee_id, jobtitle):
    cursor.execute("""
    INSERT INTO employees (firstname, lastname, age, employee_id, jobtitle)
    VALUES (?, ?, ?, ?, ?)
    """, (firstname, lastname, age, employee_id, jobtitle))
    connection.commit()


def view_employees():
    cursor.execute("SELECT * FROM employees WHERE is_active = 1")
    return cursor.fetchall()

def view_inactive_employees():
    cursor.execute("SELECT * FROM employees WHERE is_active = 0")
    return cursor.fetchall()

def reactivate_employee(employee_id):
    cursor.execute("""
    UPDATE employees
    SET is_active = 1
    WHERE employee_id = ?
    """, (employee_id,))

    connection.commit()

def search_employee_where(employee_id):
    cursor.execute(
        "Select * FROM employees WHERE employee_id = ? AND is_active = 1",
        (employee_id,)
    )
    return cursor.fetchone()

def update_employee(employee_id, firstname, lastname, age, jobtitle):
    cursor.execute("""
UPDATE employees
SET firstname = ?, lastname = ?, age = ?, jobtitle = ?
WHERE employee_id = ?
""", (firstname, lastname, age, jobtitle, employee_id))
    connection.commit()

def employee_id_exists(employee_id):
    cursor.execute(
        "SELECT * FROM employees WHERE employee_id = ?",
        (employee_id,)
    )

    return cursor.fetchone() is not None

def deactivate_employee(employee_id):
    cursor.execute("""
    UPDATE employees
    SET is_active = 0
    WHERE employee_id = ?
    """, (employee_id,))

    connection.commit()

