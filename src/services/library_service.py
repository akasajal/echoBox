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


def restore_assignments(playlist_directory):
    playlist_directory = Path(playlist_directory)

    if not playlist_directory.is_dir():
        return

    connection = get_connection()
    cursor = connection.cursor()

    # Build a filename -> song_id lookup from the freshly-scanned songs
    cursor.execute("SELECT id, path FROM songs")
    filename_to_id = {
        Path(path).name: song_id
        for song_id, path in cursor.fetchall()
    }

    for playlist_folder in playlist_directory.iterdir():
        if not playlist_folder.is_dir():
            continue

        playlist_name = playlist_folder.name

        for file in playlist_folder.iterdir():
            if not file.is_file():
                continue

            song_id = filename_to_id.get(file.name)

            if song_id is None:
                continue

            cursor.execute("""
                INSERT OR IGNORE INTO assignments (song_id, playlist)
                VALUES (?, ?)
            """, (song_id, playlist_name))

    connection.commit()
    connection.close()