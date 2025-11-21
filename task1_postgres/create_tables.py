import psycopg2
from psycopg2 import Error

def create_table(conn, create_table_sql):
    """Створює таблицю з SQL-запиту"""
    try:
        cur = conn.cursor()
        cur.execute(create_table_sql)
        conn.commit()
        print("Таблиця створена.")
    except Error as e:
        print(f"Помилка: {e}")

if __name__ == "__main__":
    try:
        conn = psycopg2.connect(
            dbname="postgres",   
            user="postgres",
            password="postgres", 
            host="localhost",
            port="5432"
        )

        sql_create_users = """
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            fullname VARCHAR(100) NOT NULL,
            email VARCHAR(100) NOT NULL UNIQUE
        );
        """

        sql_create_status = """
        CREATE TABLE IF NOT EXISTS status (
            id SERIAL PRIMARY KEY,
            name VARCHAR(50) NOT NULL UNIQUE
        );
        """

        sql_create_tasks = """
        CREATE TABLE IF NOT EXISTS tasks (
            id SERIAL PRIMARY KEY,
            title VARCHAR(100) NOT NULL,
            description TEXT,
            status_id INTEGER NOT NULL REFERENCES status(id) ON DELETE RESTRICT,
            user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE
        );
        """

        create_table(conn, sql_create_users)
        create_table(conn, sql_create_status)
        create_table(conn, sql_create_tasks)

        print("Усі таблиці створені успішно.")

    except Error as e:
        print(f"Не вдалося підключитися: {e}")
    finally:
        if conn:
            conn.close()
