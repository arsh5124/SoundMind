import sqlite3


def connect_db():

    conn = sqlite3.connect("database.db")

    return conn


def create_table():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            emotion TEXT,

            song TEXT,

            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

        )

    """)

    conn.commit()

    conn.close()


def save_history(emotion, song):

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""

        INSERT INTO history (emotion, song)

        VALUES (?, ?)

    """, (emotion, song))

    conn.commit()

    conn.close()