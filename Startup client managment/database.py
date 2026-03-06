# Import required libraries
import sqlite3
import pandas as pd
from datetime import datetime

# Database file name
DB_NAME = "startup.db"

# Function to connect to SQLite database
def connect():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

# Function to create table if not exists
def create_table():
    conn = connect()
    cursor = conn.cursor()

    # Creating tasks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,  -- unique id
            client TEXT,                           -- client name
            team TEXT,                             -- team name
            assigned_to TEXT,                      -- assigned member
            status TEXT,                           -- task status
            deadline TEXT                          -- task deadline
        )
    """)

    conn.commit()
    conn.close()

# Function to add a new task
def add_task(client, team, assigned_to, status, deadline):
    conn = connect()
    cursor = conn.cursor()

    # Insert task into database
    cursor.execute("""
        INSERT INTO tasks (client, team, assigned_to, status, deadline)
        VALUES (?, ?, ?, ?, ?)
    """, (client, team, assigned_to, status, deadline))

    conn.commit()
    conn.close()

# Function to fetch all tasks
def get_tasks():
    conn = connect()

    # Convert SQL result to pandas DataFrame
    df = pd.read_sql_query("SELECT * FROM tasks", conn)

    conn.close()
    return df

# Function to update task status
def update_status(task_id, new_status):
    conn = connect()
    cursor = conn.cursor()

    # Update specific task by id
    cursor.execute("UPDATE tasks SET status=? WHERE id=?", (new_status, task_id))

    conn.commit()
    conn.close()

# Function to calculate how many days left for deadline
def calculate_days_left(deadline):
    today = datetime.today().date()
    deadline_date = datetime.strptime(deadline, "%Y-%m-%d").date()
    return (deadline_date - today).days