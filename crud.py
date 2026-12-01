from database import get_connection

def get_messages():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM messages")
    rows = cursor.fetchall()

    conn.close()
    return rows