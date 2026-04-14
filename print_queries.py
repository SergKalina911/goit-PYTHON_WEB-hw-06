""" Цей скрипт виконує SQL-запити з папки 'queries' та виводить їх результати у зручному форматі.
Перед запуском переконайтеся, що:
1. Ви заповнили базу даних за допомогою fill_data.py.
2. У папці 'queries' є SQL-файли з правильними запитами та коментарями. 
3. Кожен SQL-файл повинен містити коментарі (рядки, що починаються з --) з описом завдання, а також
сам SQL-запит.
4. При виконанні скрипт виводить коментарі із завдання та результати запиту у табличному форматі.
Якщо запит не повертає результатів, буде виведено відповідне повідомлення.
У разі помилки при виконанні запиту, буде виведено повідомлення про помилку. """

import os
import sqlite3
from tabulate import tabulate

DB_NAME = "school.db"
QUERIES_DIR = "queries"

def run_queries():
    """ Виконує SQL-запити з папки 'queries' та виводить їх результати. """
    if not os.path.exists(QUERIES_DIR):
        print(f"Папка '{QUERIES_DIR}' не знайдена.")
        return

    if not os.path.exists(DB_NAME):
        print(f"База даних '{DB_NAME}' не знайдена. Спочатку запусти fill_data.py.")
        return
# Сортуємо файли за номером у назві (наприклад, query_1.sql, query_2.sql ...)
    files = sorted(os.listdir(QUERIES_DIR), key=lambda x: int(x.split("_")[1].split(".")[0]))

    with sqlite3.connect(DB_NAME) as con:
        cur = con.cursor()
        for filename in files:
            filepath = os.path.join(QUERIES_DIR, filename)
            print("="*80)
            print(f"📄 Виконання {filename}")
            print("="*80)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    sql_lines = f.readlines()

                # Виводимо тільки коментарі
                comments = [line.strip() for line in sql_lines if line.strip().startswith("--")]
                print("Коментарі із завдання:")
                for c in comments:
                    print(c)
                print("\nРезультат:")

                # Виконуємо сам SQL (без коментарів)
                sql = "".join([line for line in sql_lines if not line.strip().startswith("--")])
                cur.execute(sql)
                rows = cur.fetchall()

                col_names = [desc[0] for desc in cur.description] if cur.description else []
                if rows:
                    print(tabulate(rows, headers=col_names, tablefmt="grid"))
                else:
                    print("⚠️ Запит не повернув результатів.")
                print("\n")
            except Exception as e:
                print(f"❌ Помилка у {filename}: {e}\n")

if __name__ == "__main__":
    run_queries()
