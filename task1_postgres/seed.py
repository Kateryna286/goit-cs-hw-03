# seed.py
import psycopg2
from faker import Faker
import random

def seed_database():
    fake = Faker()

    conn = psycopg2.connect(
        dbname="postgres",
        user="postgres",
        password="postgres",
        host="localhost",
        port="5432"
    )
    cur = conn.cursor()

    # Додаємо статуси
    statuses = ["new", "in progress", "completed"]
    for status in statuses:
        cur.execute(
            "INSERT INTO status (name) VALUES (%s) ON CONFLICT (name) DO NOTHING;",
            (status,)
        )

    # Додаємо користувачів
    for _ in range(10):
        fullname = fake.name()
        email = fake.unique.email()
        cur.execute(
            "INSERT INTO users (fullname, email) VALUES (%s, %s) ON CONFLICT (email) DO NOTHING;",
            (fullname, email)
        )

    # Отримуємо ID користувачів і статусів
    cur.execute("SELECT id FROM users;")
    user_ids = [row[0] for row in cur.fetchall()]

    cur.execute("SELECT id FROM status;")
    status_ids = [row[0] for row in cur.fetchall()]

    # Додаємо завдання
    for _ in range(30):
        title = fake.sentence(nb_words=5).rstrip(".")
        description = fake.paragraph(nb_sentences=3)
        status_id = random.choice(status_ids)
        user_id = random.choice(user_ids)
        cur.execute(
            """
            INSERT INTO tasks (title, description, status_id, user_id)
            VALUES (%s, %s, %s, %s)
            """,
            (title, description, status_id, user_id)
        )

    conn.commit()
    cur.close()
    conn.close()
    print("✅ Дані успішно додані до бази!")

if __name__ == "__main__":
    seed_database()
