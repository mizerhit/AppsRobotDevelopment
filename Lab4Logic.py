
import sqlite3

conn = sqlite3.connect("company_data.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS logistics_bonus (
    employee_id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    salary REAL NOT NULL,
    bonus REAL NOT NULL
)
""")


cursor.execute("DELETE FROM logistics_bonus")


cursor.execute("""
SELECT id, full_name, salary
FROM Employees
WHERE department = 'Logistics'
""")

logistics_employees = cursor.fetchall()

bonus_records = []
for emp_id, name, salary in logistics_employees:
    bonus = round(salary * 0.15, 0)
    bonus_records.append((emp_id, name, salary, bonus))


cursor.executemany("""
INSERT INTO logistics_bonus (employee_id, full_name, salary, bonus)
VALUES (?, ?, ?, ?)
""", bonus_records)

conn.commit()
conn.close()


for emp_id, name, salary, bonus in bonus_records:
    print(f"{emp_id} {name} {salary} {bonus}")