from pathlib import Path
from database.connection import get_server_connection

DATABASE_DIR = Path(__file__).resolve().parent.parent / "database"

def clear_database():

    db = None
    cursor = None

    try:
        db = get_server_connection()
        cursor = db.cursor()

        #Read SQL-file
        file_path = DATABASE_DIR / "clear_db.sql"

        with open(file_path, "r", encoding="utf-8") as file:
            sql = file.read()

        #Execute SQL-file
        cursor.execute(sql)

        return True, "Database đã được xóa!"

    except Exception as error:
        return False, str(error)

    finally:
        if cursor:
            cursor.close()

        if db and db.is_connected():
            db.close()
    