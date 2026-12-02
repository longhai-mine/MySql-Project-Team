from pathlib import Path
from tkinter import messagebox
from database.connection import get_server_connection


DATABASE_DIR = Path(__file__).resolve().parent.parent / "database"


def run_sql_file(cursor, filename):

    file_path = DATABASE_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        sql = file.read()

    for statement in sql.split(";"):
        statement = statement.strip()

        if statement:
            cursor.execute(statement)


def check_exist_schema(cursor):

    cursor.execute("""
        SELECT SCHEMA_NAME
        FROM information_schema.SCHEMATA
        WHERE SCHEMA_NAME = 'student_management'
    """)

    result = cursor.fetchone()

    if result is not None:
        return False, "Database student_management đã tồn tại!"

    return True, "Database chưa tồn tại!"

def create_database():

    db = None
    cursor = None

    try:
        db = get_server_connection()
        cursor = db.cursor()

        # Kiểm tra database
        success, message = check_exist_schema(cursor)

        print("Check result:", message)

        if not success:
            return False, message

        # Chỉ tạo khi database chưa tồn tại
        run_sql_file(cursor, "schema.sql")
        run_sql_file(cursor, "students.sql")

        return True, "Tạo database thành công!"

    except Exception as error:
        return False, str(error)

    finally:
        if cursor:
            cursor.close()

        if db and db.is_connected():
            db.close()