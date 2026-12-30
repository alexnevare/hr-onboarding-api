import os
from datetime import date

import mysql.connector
from faker import Faker

DEPARTMENTS = ["Operations", "Dispatch", "Maintenance", "HR", "Finance"]
EMPLOYEE_COUNT = 200

fake = Faker("en_US")
Faker.seed(42)

connection = mysql.connector.connect(
    host="localhost",
    user="hr_app",
    password=os.environ["HR_DB_PASSWORD"],
    database="hr_reports",
)
cursor = connection.cursor()

for name in DEPARTMENTS:
    cursor.execute("INSERT INTO departments (name) VALUES (%s)", (name,))

for number in range(EMPLOYEE_COUNT):
    first_name = fake.first_name()
    last_name = fake.last_name()
    department_id = fake.random_int(1, len(DEPARTMENTS))
    hire_date = fake.date_between(date(2024, 1, 1), date(2026, 11, 30))

    cursor.execute(
        "INSERT INTO employees (first_name, last_name, department_id) VALUES (%s, %s, %s)",
        (first_name, last_name, department_id),
    )
    employee_id = cursor.lastrowid

    cursor.execute(
        "INSERT INTO employment_periods (employee_id, hire_date) VALUES (%s, %s)",
        (employee_id, hire_date),
    )

connection.commit()
connection.close()
print("Added", len(DEPARTMENTS), "departments and", EMPLOYEE_COUNT, "employees")
