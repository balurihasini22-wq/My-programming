
import csv
import json

# Function to calculate grade
def calculate_grade(total):
    if total >= 250:
        return "A"
    elif total >= 200:
        return "B"
    else:
        return "C"

# Read CSV file
students = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total = (
            int(row["Python"]) +
            int(row["Maths"]) +
            int(row["Science"])
        )

        student = {
            "name": row["Name"],
            "roll_no": row["RollNo"],
            "total": total,
            "grade": calculate_grade(total)
        }

        students.append(student)

# Read JSON file
with open("extra.json", "r") as file:
    extra_data = json.load(file)

# Combine data
for student in students:
    student["course"] = extra_data[student["roll_no"]]

# Save output JSON
with open("output.json", "w") as file:
    json.dump(students, file, indent=4)

print("STUDENT DETAILS")

for student in students:
    print(student)

print("Data saved successfully!")
