import os
from datetime import date, timedelta

import mysql.connector
from faker import Faker

DEPARTMENTS = ["Operations", "Dispatch", "Maintenance", "HR", "Finance"]
EMPLOYEE_COUNT = 200
LEAVER_COUNT = 30
REHIRE_COUNT = 5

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

# Hire everyone
people = []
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
    people.append((employee_id, hire_date))

# Some people leave: fill in their empty last day
leavers = []
for employee_id, hire_date in people[:LEAVER_COUNT]:
    last_day = fake.date_between(hire_date, date(2026, 12, 15))
    cursor.execute(
        "UPDATE employment_periods SET termination_date = %s WHERE employee_id = %s",
        (last_day, employee_id),
    )
    leavers.append((employee_id, last_day))

# A few come back: add a new line and keep the old one
for employee_id, last_day in leavers[:REHIRE_COUNT]:
    return_date = fake.date_between(last_day + timedelta(days=1), date(2026, 12, 28))
    cursor.execute(
        "INSERT INTO employment_periods (employee_id, hire_date) VALUES (%s, %s)",
        (employee_id, return_date),
    )

connection.commit()
connection.close()
print("Added", EMPLOYEE_COUNT, "employees,", LEAVER_COUNT, "who left and", REHIRE_COUNT, "who came back")
