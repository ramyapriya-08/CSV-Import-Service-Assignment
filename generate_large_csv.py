import csv
import random

departments = ["Engineering", "Sales", "Marketing", "Finance", "HR"]

with open("employees_1million.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["employee_id", "name", "email", "department", "salary"])
    for i in range(1_000_000):
        writer.writerow([
            f"E{i}",
            f"Employee{i}",
            f"employee{i}@example.com",
            random.choice(departments),
            random.randint(30000, 150000),
        ])

print("Done: employees_1million.csv created")