
import sqlite3


conn = sqlite3.connect("company_data.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS Employees (
    id INTEGER PRIMARY KEY,
    full_name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL,
    hire_date TEXT NOT NULL
)
""")


employees_data = [

    (1, 'Ivan Petrov', 'Logistics', 60000.00, '2020-03-15'),
    (2, 'Anna Smirnova', 'Logistics', 58000.00, '2019-07-22'),
    (3, 'Dmitry Kozlov', 'Logistics', 62000.00, '2021-01-10'),
    (4, 'Elena Volkova', 'Logistics', 59000.00, '2020-11-05'),
    (5, 'Sergey Orlov', 'Logistics', 61000.00, '2018-09-30'),
    (6, 'Maria Lebedeva', 'Logistics', 57000.00, '2022-02-14'),
    (7, 'Alexey Morozov', 'Logistics', 63000.00, '2021-08-19'),
    (8, 'Olga Nikolaeva', 'Logistics', 58500.00, '2020-05-12'),
    (9, 'Viktor Popov', 'Logistics', 60500.00, '2019-12-03'),
    (10, 'Natalia Sokolova', 'Logistics', 59500.00, '2021-04-25'),
    (11, 'Pavel Vinogradov', 'Logistics', 61500.00, '2020-10-17'),
    (12, 'Tatiana Belova', 'Logistics', 57500.00, '2022-01-08'),
    (13, 'Mikhail Fedorov', 'Logistics', 62500.00, '2019-04-11'),
    (14, 'Yulia Dmitrieva', 'Logistics', 60000.00, '2021-06-30'),
    (15, 'Roman Sergeev', 'Logistics', 59000.00, '2020-08-22'),
    (16, 'Daria Komarova', 'Logistics', 61000.00, '2019-06-14'),
    (17, 'Andrey Volkov', 'Logistics', 58000.00, '2021-03-09'),
    (18, 'Irina Zaytseva', 'Logistics', 62000.00, '2020-07-21'),
    (19, 'Konstantin Efimov', 'Logistics', 59500.00, '2018-11-30'),
    (20, 'Svetlana Guseva', 'Logistics', 60500.00, '2022-04-05'),


    (21, 'Alex Johnson', 'IT', 95000.00, '2019-05-20'),
    (22, 'Ben Williams', 'Sales', 72000.00, '2020-02-14'),
    (23, 'Chris Brown', 'Finance', 85000.00, '2021-08-10'),
    (24, 'Diana Miller', 'HR', 56000.00, '2020-11-03'),
    (25, 'Evan Davis', 'IT', 98000.00, '2018-09-17'),
    (26, 'Fiona Garcia', 'Marketing', 68000.00, '2022-01-25'),
    (27, 'George Rodriguez', 'Sales', 70000.00, '2021-04-12'),
    (28, 'Helen Martinez', 'Finance', 82000.00, '2019-12-08'),
    (29, 'Ian Hernandez', 'IT', 93000.00, '2020-06-30'),
    (30, 'Julia Lopez', 'HR', 55000.00, '2021-10-19'),
    (31, 'Kevin Gonzalez', 'R&D', 90000.00, '2020-03-22'),
    (32, 'Laura Wilson', 'Support', 52000.00, '2022-02-11'),
    (33, 'Mike Anderson', 'IT', 96000.00, '2019-07-05'),
    (34, 'Nina Thomas', 'Sales', 71000.00, '2021-01-18'),
    (35, 'Oleg Taylor', 'Finance', 84000.00, '2020-09-14'),
    (36, 'Paula Moore', 'Marketing', 67000.00, '2018-10-29'),
    (37, 'Quinn Jackson', 'HR', 57000.00, '2022-03-07'),
    (38, 'Ryan White', 'IT', 94000.00, '2021-05-23'),
    (39, 'Sofia Harris', 'R&D', 89000.00, '2020-12-01'),
    (40, 'Tom Martin', 'Support', 53000.00, '2019-04-16'),
    (41, 'Uma Thompson', 'Sales', 73000.00, '2021-07-09'),
    (42, 'Viktor Garcia', 'Finance', 86000.00, '2020-01-30'),
    (43, 'Wendy Martinez', 'IT', 97000.00, '2022-05-12'),
    (44, 'Xander Robinson', 'HR', 54000.00, '2019-08-22'),
    (45, 'Yana Clark', 'Marketing', 69000.00, '2021-02-14'),
    (46, 'Zach Lewis', 'R&D', 91000.00, '2020-10-05'),
    (47, 'Aaron Lee', 'Support', 51000.00, '2018-12-11'),
    (48, 'Bella Walker', 'Sales', 74000.00, '2022-06-20'),
    (49, 'Carl Hall', 'Finance', 83000.00, '2021-09-28'),
    (50, 'Dina Allen', 'IT', 99000.00, '2020-04-17'),
    (51, 'Egor Young', 'HR', 58000.00, '2019-11-09'),
    (52, 'Felix King', 'Marketing', 66000.00, '2021-11-30'),
    (53, 'Gina Wright', 'R&D', 88000.00, '2020-08-13'),
    (54, 'Hugo Scott', 'Support', 50000.00, '2022-07-01'),
    (55, 'Ira Green', 'Sales', 75000.00, '2019-01-25'),
    (56, 'Jack Baker', 'Finance', 87000.00, '2021-03-22'),
    (57, 'Kira Adams', 'IT', 92000.00, '2020-05-04'),
    (58, 'Leo Nelson', 'HR', 59000.00, '2018-07-19'),
    (59, 'Mia Carter', 'Marketing', 70000.00, '2022-08-15'),
    (60, 'Nik Hill', 'R&D', 85000.00, '2021-12-07'),
    (61, 'Oksana Mitchell', 'Support', 52000.00, '2020-02-28'),
    (62, 'Peter Perez', 'Sales', 76000.00, '2019-03-14'),
    (63, 'Quincy Roberts', 'Finance', 81000.00, '2021-06-11'),
    (64, 'Rita Turner', 'IT', 95000.00, '2020-07-29'),
    (65, 'Sam Phillips', 'HR', 53000.00, '2022-09-03'),
    (66, 'Tina Campbell', 'Marketing', 65000.00, '2019-05-06'),
    (67, 'Uriah Parker', 'R&D', 87000.00, '2021-08-17'),
    (68, 'Vera Evans', 'Support', 51000.00, '2020-11-22'),
    (69, 'Will Edwards', 'Sales', 77000.00, '2018-06-10'),
    (70, 'Xenia Collins', 'Finance', 80000.00, '2022-01-19'),
    (71, 'Yuri Stewart', 'IT', 93000.00, '2021-04-05'),
    (72, 'Zara Sanchez', 'HR', 56000.00, '2020-09-27'),
    (73, 'Adam Morris', 'Marketing', 68000.00, '2019-10-14'),
    (74, 'Bella Rogers', 'R&D', 89000.00, '2021-10-30'),
    (75, 'Cody Reed', 'Support', 53000.00, '2020-12-15'),
    (76, 'Dana Cook', 'Sales', 78000.00, '2022-02-28'),
    (77, 'Eli Morgan', 'Finance', 82000.00, '2019-02-11'),
    (78, 'Faye Bell', 'IT', 96000.00, '2021-07-22'),
    (79, 'Gus Murphy', 'HR', 57000.00, '2020-03-09'),
    (80, 'Hana Bailey', 'Marketing', 69000.00, '2018-08-05'),
    (81, 'Ian Rivera', 'R&D', 90000.00, '2022-04-18'),
    (82, 'Jia Cooper', 'Support', 52000.00, '2021-01-07'),
    (83, 'Kai Richardson', 'Sales', 79000.00, '2020-06-14'),
    (84, 'Lena Cox', 'Finance', 83000.00, '2019-09-23'),
    (85, 'Max Howard', 'IT', 97000.00, '2021-11-12'),
    (86, 'Nora Ward', 'HR', 55000.00, '2020-10-30'),
    (87, 'Owen Torres', 'Marketing', 67000.00, '2022-05-25'),
    (88, 'Pia Peterson', 'R&D', 86000.00, '2019-12-19'),
    (89, 'Quinn Gray', 'Support', 50000.00, '2021-02-03'),
    (90, 'Ray Ramirez', 'Sales', 80000.00, '2020-01-15'),
    (91, 'Sia James', 'Finance', 84000.00, '2018-11-07'),
    (92, 'Troy Watson', 'IT', 94000.00, '2022-03-14'),
    (93, 'Una Brooks', 'HR', 58000.00, '2021-05-06'),
    (94, 'Vic Kelly', 'Marketing', 66000.00, '2020-08-24'),
    (95, 'Wes Sanders', 'R&D', 88000.00, '2019-07-11'),
    (96, 'Xena Price', 'Support', 51000.00, '2021-09-13'),
    (97, 'Yan Bennett', 'Sales', 81000.00, '2020-04-29'),
    (98, 'Zoe Wood', 'Finance', 85000.00, '2022-06-07'),
    (99, 'Artur Barnes', 'IT', 91000.00, '2019-10-22'),
    (100, 'Lina Ross', 'HR', 54000.00, '2021-12-20')
]


cursor.executemany("""
INSERT OR REPLACE INTO Employees (id, full_name, department, salary, hire_date)
VALUES (?, ?, ?, ?, ?)
""", employees_data)

conn.commit()
conn.close()

print("База данных 'company_data.db' создана.")
