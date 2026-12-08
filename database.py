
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


def add_employee(firstname, lastname, age, employee_id, jobtitle):
    cursor.execute("""
    INSERT INTO employees (firstname, lastname, age, employee_id, jobtitle)
    VALUES (?, ?, ?, ?, ?)
    """, (firstname, lastname, age, employee_id, jobtitle))
    connection.commit()


def view_employees():
    cursor.execute("SELECT * FROM employees")
    return cursor.fetchall()

def search_employee_where(employee_id):
    cursor.execute(
        "Select * FROM employees WHERE employee_id = ?",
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

