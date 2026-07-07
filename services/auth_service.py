import bcrypt
from database.database import get_connection


def create_admin():

    conn = get_connection()
    cursor = conn.cursor()

    username = input("Admin Username: ")
    password = input("Password: ")

    hashed = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    cursor.execute("""
        INSERT INTO users
        (
            username,
            password,
            role
        )
                   
        VALUES (?, ?, ?)
    """,
    
    (
        username,
        hashed.decode(),
        "Admin"
    ))

    conn.commit()
    conn.close()

    print("Admin account created!")


def login():

    conn = get_connection()
    cursor = conn.cursor()

    username = input("Username: ")
    password = input("Password: ")

    cursor.execute("""
        SELECT
            password,
            role
        FROM users
        WHERE username=?
    """, (username,))

    user = cursor.fetchall()
    conn.close()

    if user is None:

        print("User not found.")

        return None
    
    stored_password = user[0]

    role = user[1]

    if bcrypt.checkpw(
        password.encode(),
        stored_password.encode()
    ):
        
        print(f"\nWlcome {username}!")

        return role
    print("Incorrect password.")

    return None