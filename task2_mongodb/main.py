"""
CRUD для MongoDB (PyMongo) по колекції котів.

Документ має вигляд:
{
    "_id": ObjectId(...),
    "name": "barsik",
    "age": 3,
    "features": ["ходить в капці", "дає себе гладити", "рудий"]
}
"""

from typing import List
from pprint import pprint

from pymongo import MongoClient, errors


MONGO_URI = "mongodb://localhost:27017" 
DB_NAME = "cats_db"
COLLECTION_NAME = "cats"


def get_collection():
    """
    Повертає підключену колекцію MongoDB.
    Якщо немає з’єднання – завершує програму з повідомленням про помилку
    """
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=3000)
    try:
        client.admin.command("ping")
    except errors.PyMongoError as e:
        raise SystemExit(f"Не вдалося підключитись до MongoDB: {e}")
    db = client[DB_NAME]
    return db[COLLECTION_NAME]


# CREATE


def create_cat(name: str, age: int, features: List[str]) -> None:
    """Створює нового кота в колекції"""
    coll = get_collection()
    try:
        doc = {"name": name, "age": age, "features": features}
        result = coll.insert_one(doc)
        print(f"Кота '{name}' додано, _id = {result.inserted_id}")
    except errors.PyMongoError as e:
        print(f"Помилка створення: {e}")


# READ 


def read_all() -> None:
    """Виводить усіх котів з колекції"""
    coll = get_collection()
    try:
        docs = list(coll.find())
        if not docs:
            print("Колекція порожня")
            return
        for doc in docs:
            pprint(doc)
    except errors.PyMongoError as e:
        print(f"Помилка читання: {e}")


def read_by_name(name: str) -> None:
    """Виводить інформацію про кота за ім'ям"""
    coll = get_collection()
    try:
        doc = coll.find_one({"name": name})
        if doc:
            pprint(doc)
        else:
            print("Кота з таким ім'ям не знайдено")
    except errors.PyMongoError as e:
        print(f"Помилка пошуку: {e}")


# UPDATE


def update_age(name: str, new_age: int) -> None:
    """Оновлює вік кота за ім’ям."""
    coll = get_collection()
    try:
        result = coll.update_one({"name": name}, {"$set": {"age": new_age}})
        if result.matched_count:
            print("Вік котика оновлено")
        else:
            print("Кота з таким імʼям не знайдено.")
    except errors.PyMongoError as e:
        print(f"Помилка оновлення: {e}")


def add_feature(name: str, feature: str) -> None:
    """Додає нову характеристику коту (без дублювань)"""
    coll = get_collection()
    try:
        result = coll.update_one(
            {"name": name},
            {"$addToSet": {"features": feature}}, 
        )
        if result.matched_count:
            print("Характеристику додано")
        else:
            print("Котика з таким імʼям не знайдено.")
    except errors.PyMongoError as e:
        print(f"Помилка оновлення: {e}")


# DELETE


def delete_by_name(name: str) -> None:
    """Видаляє кота за ім’ям"""
    coll = get_collection()
    try:
        result = coll.delete_one({"name": name})
        if result.deleted_count:
            print("Кота видалено")
        else:
            print("Кота з таким імʼям не знайдено")
    except errors.PyMongoError as e:
        print(f"Помилка видалення: {e}")


def delete_all() -> None:
    """Видаляє всі записи з колекції"""
    coll = get_collection()
    try:
        coll.delete_many({})
        print("Усі записи видалено.")
    except errors.PyMongoError as e:
        print(f"Помилка очищення: {e}")


# Інтерактивне меню


def print_menu():
    print(
        """
=== Меню котів ===
1. Показати всіх котів
2. Знайти кота за ім'ям
3. Додати кота
4. Оновити вік кота
5. Додати характеристику коту
6. Видалити кота за ім'ям
7. Видалити всіх котів
0. Вийти
"""
    )


def main():
    while True:
        print_menu()
        choice = input("Ваш вибір: ").strip()

        if choice == "1":
            read_all()

        elif choice == "2":
            name = input("Введіть ім'я кота: ").strip()
            read_by_name(name)

        elif choice == "3":
            name = input("Ім'я кота: ").strip()
            age_str = input("Вік кота (ціле число): ").strip()
            features_str = input(
                "Характеристики через кому (наприклад: рудий, жирний): "
            ).strip()
            try:
                age = int(age_str)
            except ValueError:
                print("Вік має бути числом")
                continue
            features = [f.strip() for f in features_str.split(",") if f.strip()]
            create_cat(name, age, features)

        elif choice == "4":
            name = input("Ім'я кота: ").strip()
            age_str = input("Новий вік: ").strip()
            try:
                age = int(age_str)
            except ValueError:
                print("Вік має бути числом")
                continue
            update_age(name, age)

        elif choice == "5":
            name = input("Ім'я кота: ").strip()
            feature = input("Нова характеристика: ").strip()
            add_feature(name, feature)

        elif choice == "6":
            name = input("Ім'я кота: ").strip()
            delete_by_name(name)

        elif choice == "7":
            confirm = input("Точно видалити всіх котів? (y/n): ").strip().lower()
            if confirm == "yes":
                delete_all()
            else:
                print("Операцію скасовано.")

        elif choice == "0":
            print("Вихід...")
            break

        else:
            print("Невірний вибір.")


if __name__ == "__main__":
    print(">>> MongoDB CRUD для котів")
    main()
