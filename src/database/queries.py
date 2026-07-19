from src.database.database import get_connection


def insert_song(song):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO songs
        (
            path,
            title,
            artist,
            album,
            genre,
            duration
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        song["path"],
        song["title"],
        song["artist"],
        song["album"],
        song["genre"],
        song["duration"]
    ))

    connection.commit()
    connection.close()


def get_next_song(exclude_ids=None):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        SELECT
            s.id,
            s.path,
            s.title,
            s.artist,
            s.album,
            s.genre,
            s.duration
        FROM songs s
        LEFT JOIN assignments a
            ON s.id = a.song_id
        WHERE a.song_id IS NULL
    """

    params = []

    if exclude_ids:

        placeholders = ",".join("?" * len(exclude_ids))

        query += f"""
            AND s.id NOT IN ({placeholders})
        """

        params.extend(exclude_ids)

    query += """
        ORDER BY s.id
        LIMIT 1
    """

    cursor.execute(query, params)

    song = cursor.fetchone()

    connection.close()

    return song


def assign_song(song_id, playlist):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO assignments(song_id, playlist)
        VALUES (?, ?)
    """, (song_id, playlist))

    connection.commit()
    connection.close()


def unassign_song(song_id, playlist):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM assignments
        WHERE song_id = ?
        AND playlist = ?
    """, (song_id, playlist))

    connection.commit()
    connection.close()


def get_total_songs():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM songs
    """)

    total = cursor.fetchone()[0]

    connection.close()

    return total


def get_processed_songs():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(DISTINCT song_id)
        FROM assignments
    """)

    total = cursor.fetchone()[0]

    connection.close()

    return total

def get_playlist_count(playlist):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM assignments
        WHERE playlist = ?
    """, (playlist,))

    count = cursor.fetchone()[0]

    connection.close()

    return count

def song_exists(file_path):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT 1
        FROM songs
        WHERE path = ?
        """,
        (str(file_path),),
    )

    exists = cursor.fetchone() is not None

    connection.close()

    return exists

def clear_library():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM songs")

    connection.commit()
    connection.close()