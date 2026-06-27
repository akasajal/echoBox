from src.database.database import get_connection


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS songs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            path TEXT NOT NULL UNIQUE,
            title TEXT,
            artist TEXT,
            album TEXT,
            genre TEXT,
            duration INTEGER,
            processed INTEGER DEFAULT 0
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            song_id  INTEGER,
            playlist TEXT,
            PRIMARY KEY (song_id, playlist)
        )
    """)

    connection.commit()
    connection.close()