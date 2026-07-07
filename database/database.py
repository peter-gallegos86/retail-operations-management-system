import sqlite3
DATABASE_NAME = "retail.db"


def get_connection():
    """Create and return a connection to the SQlite database."""
    return sqlite3.connect(DATABASE_NAME)