from pathlib import Path

from src.database.database import get_connection


def validate_assignments(playlist_directory):

    playlist_directory = Path(playlist_directory)

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
                   SELECT name
                   FROM sqlite_master
                   WHERE type = 'table'
                     AND name = 'assignments'
                   """)

    if cursor.fetchone() is None:
        connection.close()
        return

    cursor.execute("""
        SELECT
            a.song_id,
            a.playlist,
            s.path
        FROM assignments a
        JOIN songs s
            ON s.id = a.song_id
    """)

    assignments = cursor.fetchall()

    for song_id, playlist, song_path in assignments:

        filename = Path(song_path).name

        destination = (
            playlist_directory
            / playlist
            / filename
        )

        if not destination.exists():

            cursor.execute("""
                DELETE FROM assignments
                WHERE song_id = ?
            """, (song_id,))

    connection.commit()
    connection.close()