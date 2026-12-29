"""
Database connection module for SQLite.
Handles connection, table creation, and foreign key enforcement.
"""

import sqlite3
import os

# Database file path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "inventory.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")


def get_connection():
    """
    Create and return a SQLite connection.
    Enables foreign key enforcement.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row  # Access columns by name
    return conn


def initialize_database():
    """
    Create database and all tables if they don't exist.
    Reads schema.sql and executes it.
    """
    # Ensure database folder exists
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    conn = get_connection()
    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            schema = f.read()
        conn.executescript(schema)
        conn.commit()
        print("[DB] Database initialized successfully.")
    except FileNotFoundError:
        print("[ERROR] schema.sql not found!")
    except sqlite3.Error as e:
        print(f"[ERROR] Database initialization failed: {e}")
    finally:
        conn.close()


def execute_query(query, params=(), fetch_one=False, fetch_all=False):
    """
    Execute a SELECT query and return results.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(query, params)
        if fetch_one:
            return cursor.fetchone()
        if fetch_all:
            return cursor.fetchall()
        return None
    except sqlite3.Error as e:
        print(f"[ERROR] Query failed: {e}")
        return None
    finally:
        conn.close()


def execute_commit(query, params=()):
    """
    Execute an INSERT/UPDATE/DELETE query and commit.
    Returns (success, lastrowid_or_error).
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        return True, cursor.lastrowid
    except sqlite3.IntegrityError as e:
        return False, f"Integrity error: {e}"
    except sqlite3.Error as e:
        return False, f"Database error: {e}"
    finally:
        conn.close()


if __name__ == "__main__":
    # Test: initialize database
    initialize_database()
    print("DB path:", DB_PATH)