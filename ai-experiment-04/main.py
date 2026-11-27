"""Experiment 4: Lists, tuples, dictionaries, text files and CSV files."""
import csv
import tempfile
from pathlib import Path

students = [
    {"RollNo": 101, "Name": "Anitha", "Department": "CSE", "Mark": 86},
    {"RollNo": 102, "Name": "Bala", "Department": "CSE", "Mark": 91},
    {"RollNo": 103, "Name": "Chitra", "Department": "ECE", "Mark": 78},
]
course = ("Python", 4)
print("Course tuple:", course)

# Use temporary files so the repository keeps one program and one output per experiment.
with tempfile.TemporaryDirectory(prefix="ai_lab_experiment_04_") as temp:
    folder = Path(temp)
    with (folder / "students.txt").open("w", encoding="utf-8") as file:
        for student in students:
            file.write(f"{student['RollNo']}, {student['Name']}, {student['Department']}, {student['Mark']}\n")
    print("\nStudent records saved to text file:")
    print((folder / "students.txt").read_text(encoding="utf-8"), end="")

    with (folder / "students.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=students[0].keys())
        writer.writeheader()
        writer.writerows(students)
    print("\nStudent records read from CSV:")
    with (folder / "students.csv").open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            print(row)
