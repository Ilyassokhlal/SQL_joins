import sqlite3

connection = sqlite3.connect(":memory:")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

# Creating the tables

cursor.execute("""
    CREATE TABLE departments(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               location TEXT NOT NULL
    )
""")

cursor.execute("""
    CREATE TABLE employees(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               role TEXT NOT NULL,
               salary REAL,
               department_id INTEGER NOT NULL,
               FOREIGN KEY (department_id) REFERENCES departments(id)
    )
""")

cursor.execute("""
    CREATE TABLE projects(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               title TEXT NOT NULL,
               employee_id INTEGER NOT NULL,
               FOREIGN KEY (employee_id) REFERENCES employees(id)
    )
""")

print("\nTables Created!")


# Adding Data


departments = [
    ("Sales", "New York"),
    ("Marketing", "Los Angeles"),
    ("Legal", "Miami"),
    ("IT","San Francisco"),
]

cursor.executemany(
    "INSERT INTO departments (name, location) VALUES (?, ?)",
    departments
)

employees = [
    ("Josh", "Lawyer", 200000, 1),
    ("Tobi", "Lawyer", 300000, 1),
    ("Simon", "Sales-person", 300000, 2),
    ("Jide", "Sales-person", 400000, 2),
    ("Vik", "Project Manager", 500000, 3),
    ("Harry", "Creative Director", 400000, 3),
    ("Ethan", "Paralegal", 80000, 1),
    ("Deji", "Intern", 50000, 1),
]

cursor.executemany(
    "INSERT INTO employees (name, role, salary, department_id) VALUES (?, ?, ?, ?)",
    employees
)

projects = [
    ("Court Case", 1),
    ("Super Bowl Ad", 5),
    ("New Sales Strategy", 3),
    ("Summer 2026 Campaign", 5),
]

cursor.executemany(
    "INSERT INTO projects (title, employee_id) VALUES (?, ?)",
    projects
)

connection.commit()
print("\n=== Data Inserted! ===")

# Query 1: Listing all employees with their department name (INNER JOIN)

print("\n=== All Employees ===")
cursor.execute("""
    SELECT employee.name, department.name
    FROM employees employee
    INNER JOIN departments department ON employee.department_id = department.id
    ORDER BY employee.name, department.name
""")

for row in cursor.fetchall():
    print(f"    Name: {row[0]} | Department: {row[1]}")


# Query 2: Listing all departments with or without employees
print("\n=== All Departmens ===")
cursor.execute("""
    SELECT department.name, employee.name
    FROM departments department
    LEFT JOIN employees employee ON employee.department_id = department.id
    ORDER BY department.name, employee.name
""")

for row in cursor.fetchall():
    employee = row[1] if row [1] else "No Employees At This Department!"
    print(f"    {row[0]} | ({employee})")

# Query 3: Listing all employees and their corresponding project whether they have one or not.
print("\n=== All Employees & Their Projects ===")
cursor.execute("""
    SELECT employee.name, project.title
    FROM employees employee
    LEFT JOIN projects project ON project.employee_id = employee.id
    ORDER BY employee.name, project.title
""")

for row in cursor.fetchall():
    project = row[1] if row[1] else "No Assigned Project!"
    print(f"Name:   {row[0]} |    Project: {project}")

# Query 4: Listing Employees with no project
print("\n=== All Employees Without Projects ===")
cursor.execute("""
    SELECT employee.name
    FROM employees employee
    LEFT JOIN projects project ON project.employee_id = employee.id
    WHERE project.id IS NULL
""")

for row in cursor.fetchall():
    print(f"{row[0]}")

# Query 5: Listing all projects with project lead's name abd their department name

print("\n=== Project, Project Lead & Department ===")
cursor.execute("""
    SELECT project.title, employee.name, department.name
    FROM projects project
    INNER JOIN employees employee ON project.employee_id = employee.id
    INNER JOIN departments department ON employee.department_id = department.id
    ORDER BY project.title, employee.name, department.name
""")

for row in cursor.fetchall():
    print(f"Project: {row[0]}   | Project-Lead: {row[1]}    | Department: {row[2]}")



connection.close()