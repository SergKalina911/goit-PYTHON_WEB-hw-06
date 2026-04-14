""" Цей скрипт створює базу даних та заповнює її випадковими даними для студентів, груп, вчителів,
предметів та оцінок. Використовується бібліотека Faker для генерації випадкових імен та назв. """

from random import randint
# from datetime import datetime
import sqlite3
from faker import Faker


NUMBER_STUDENTS = 50
NUMBER_GROUPS = 3
NUMBER_TEACHERS = 5
NUMBER_SUBJECTS = 8
MAX_GRADES_PER_STUDENT = 20

fake = Faker()

def create_db():
    """ Створює базу даних та таблиці, використовуючи SQL-скрипт. """

    # Читаємо SQL-скрипт у правильному кодуванні UTF-8
    with open("school.sql", "r", encoding="utf-8") as f:
        sql = f.read()
    with sqlite3.connect("school.db") as con:
        cur = con.cursor()
        cur.executescript(sql)

def fill_data():
    """ Заповнює базу даних випадковими даними для студентів, груп, вчителів,
    предметів та оцінок. """

    with sqlite3.connect("school.db") as con:
        cur = con.cursor()

        # Groups
        groups = [f"Group {i+1}" for i in range(NUMBER_GROUPS)]
        cur.executemany("INSERT INTO groups(group_name) VALUES (?)", [(g,) for g in groups])

        # Teachers
        teachers = [fake.name() for _ in range(NUMBER_TEACHERS)]
        cur.executemany("INSERT INTO teachers(name) VALUES (?)", [(t,) for t in teachers])

        # Subjects
        subjects = [fake.job() for _ in range(NUMBER_SUBJECTS)]
        cur.executemany("INSERT INTO subjects(subject_name, teacher_id) VALUES (?, ?)",
                        [(s, randint(1, NUMBER_TEACHERS)) for s in subjects])

        # Students
        students = [fake.name() for _ in range(NUMBER_STUDENTS)]
        cur.executemany("INSERT INTO students(name, group_id) VALUES (?, ?)",
                        [(s, randint(1, NUMBER_GROUPS)) for s in students])
        # Grades
        for student_id in range(1, NUMBER_STUDENTS+1):
            for _ in range(randint(10, MAX_GRADES_PER_STUDENT)):
                subject_id = randint(1, NUMBER_SUBJECTS)
                grade = randint(60, 100)
                # Перетворюємо дату у рядок ISO
                date_of = fake.date_between(start_date="-1y", end_date="today").isoformat()
                cur.execute("INSERT INTO grades(student_id, subject_id, grade, date_of) VALUES (?, ?, ?, ?)",
                            (student_id, subject_id, grade, date_of))

if __name__ == "__main__":
    create_db()
    fill_data()
