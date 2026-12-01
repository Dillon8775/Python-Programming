import sqlite3 as db

from business_tier import Assignment
from business_tier import Employee
from business_tier import Task

DATABASE_FILE:str = "helpdesk.db"

def get_connection():
    """
    :return: the connection for the database file
    """
    return db.connect(DATABASE_FILE)

def get_cursor():
    """
    :return: the cursor for a valid connection
    """
    return get_connection().cursor()

def commit_and_close():
    """
    Commits and closes a connection
    :return: None
    """
    conn = get_connection()
    conn.commit()
    conn.close()

def drop_data(cursor):
    """
    Drops all existing data in a database
    :param cursor: the database to delete from
    :return: None
    """

    cursor.execute("""  
        DELETE FROM Employee
        """)

    cursor.execute("""
        DELETE FROM Task
        """)

    cursor.execute("""
        DELETE FROM Assignment
        """)

def insert_data(cursor):
    """
    Inserts new data into a database
    :param cursor: the database to insert new data into
    :return: None
    """

    employees = [
        Employee(1, "Maya", "Lin", "555-0101", "maya.lin@helpdesk.local"),
        Employee(2, "Devon", "Brooks", "555-0102", "devon.brooks@helpdesk.local"),
        Employee(3, "Carlos", "Mendez", "555-0103", "carlos.mendez@helpdesk.local"),
        Employee(4, "Hannah", "Patel", "555-0104", "hannah.patel@helpdesk.local"),
        Employee(5, "Noah", "Kim", "555-0105", "noah.kim@helpdesk.local"),
    ]

    tasks = [
        Task(1, "Northside Bakery", "POS terminal network fix", 149.99, 2.0),
        Task(2, "Oakridge Dental", "Email setup on workstations", 225.50, 3.5),
        Task(3, "Harbor Logistics", "VPN and firewall check", 350.00, 4.0),
        Task(4, "Pinecrest Auto", "Printer server setup", 95.00, 1.5),
        Task(5, "Summit Legal", "Shared drive and backup check", 275.25, 3.0),
    ]

    assignments = [
        Assignment(1, 1, 1, "yes"),
        Assignment(2, 1, 2, "no"),
        Assignment(3, 2, 1, "yes"),
        Assignment(4, 2, 3, "no"),
        Assignment(5, 3, 2, "yes"),
        Assignment(6, 3, 5, "no"),
        Assignment(7, 4, 3, "yes"),
        Assignment(8, 4, 5, "yes"),
        Assignment(9, 1, 3, "no"),
        Assignment(10, 2, 2, "no"),
    ]

    # Insert new data into tables
    cursor.executemany(
        "INSERT OR IGNORE INTO Employee VALUES (?, ?, ?, ?, ?)",
        [
            (e.getId(), e.getFirstName(), e.getLastName(), e.getPhoneNumber(), e.getEmail())
            for e in employees
        ],
    )

    cursor.executemany(
        "INSERT OR IGNORE INTO Task VALUES (?, ?, ?, ?, ?)",
        [
            (t.getId(), t.getCustomerName(), t.getJobDescription(), t.getPriceCharged(), t.getEstHours())
            for t in tasks
        ],
    )

    cursor.executemany(
        "INSERT OR IGNORE INTO Assignment VALUES (?, ?, ?, ?)",
        [
            (a.getId(), a.getEmployeeId(), a.getTaskId(), a.isCompleted())
            for a in assignments
        ],
    )

def create_data(cursor):
    """
    Creates fresh data in a database
    :param cursor: the database to create new data in
    :return: None
    """

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Employee (
            id INTEGER PRIMARY KEY,
            first_name TEXT,
            last_name TEXT,
            phone_number TEXT,
            email TEXT
        )
        """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Task (
            task_id INTEGER PRIMARY KEY,
            customer_name TEXT,
            job_description TEXT,
            price_charged FLOAT,
            estimated_hours INTEGER
        )
        """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Assignment (
            assignment_id INTEGER PRIMARY KEY,
            employee_id INTEGER,
            task_id INTEGER,
            completed TEXT
        )
        """)

def initialize_database():
    """
    Initializes the sqlite3 helpdask.db database by deleting all existing
    data from a previous run and re-generating the new data
    :return: None
    """

    # Create the connection
    conn = db.connect(DATABASE_FILE)
    cursor = conn.cursor()

    # Drop existing data
    drop_data(cursor)

    # Create table data using sqlite3
    create_data(cursor)

    # Create data using classes
    insert_data(cursor)

    conn.commit()
    conn.close()