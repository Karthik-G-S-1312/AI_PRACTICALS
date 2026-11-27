"""Experiment 12: Generate technical explanations and code templates."""
import pandas as pd
from pathlib import Path
import tempfile

tasks = [
    ["G101", "CSV Data Analysis", "Beginner Python student", "Create a Python function to calculate the average of numeric values in a CSV column.", "Validate the column, ignore missing values and round the average to two decimals."],
    ["G102", "Temperature Conversion", "Beginner Python student", "Generate a function to convert Celsius to Fahrenheit.", "Accept numeric input and use F = (C * 9/5) + 32."],
    ["G103", "Password Validation", "Intermediate Python student", "Generate a password-strength checker.", "Check length, uppercase, lowercase, digit and special character."],
    ["G104", "List Statistics", "Beginner Python student", "Generate a function to find minimum, maximum and range.", "Reject an empty list and return the three statistics."],
    ["G105", "Text Analysis", "Beginner Python student", "Generate a function to count total and unique words.", "Normalize case and remove punctuation before counting."],
]
df = pd.DataFrame(tasks, columns=["Task_ID", "Topic", "Audience", "Task_Description", "Requirements"])
templates = {
    "CSV Data Analysis": 'import pandas as pd\ndef column_average(filename, column):\n    data = pd.read_csv(filename)\n    if column not in data.columns:\n        raise ValueError("Column not found")\n    values = pd.to_numeric(data[column], errors="coerce").dropna()\n    if values.empty:\n        raise ValueError("No numeric values available")\n    return round(values.mean(), 2)\n',
    "Temperature Conversion": 'def celsius_to_fahrenheit(celsius):\n    if not isinstance(celsius, (int, float)):\n        raise TypeError("Temperature must be numeric")\n    return round((celsius * 9 / 5) + 32, 2)\n',
    "Password Validation": 'def check_password(password):\n    checks = {"Minimum 8 characters": len(password) >= 8, "Uppercase": any(c.isupper() for c in password), "Lowercase": any(c.islower() for c in password), "Digit": any(c.isdigit() for c in password), "Special character": any(not c.isalnum() for c in password)}\n    for rule, passed in checks.items():\n        print(rule, ":", "Pass" if passed else "Fail")\n    return all(checks.values())\n',
    "List Statistics": 'def list_statistics(values):\n    if not values:\n        raise ValueError("List cannot be empty")\n    return {"minimum": min(values), "maximum": max(values), "range": max(values) - min(values)}\n',
    "Text Analysis": 'import string\ndef analyze_text(text):\n    cleaned = text.translate(str.maketrans("", "", string.punctuation)).lower()\n    words = cleaned.split()\n    return {"total_words": len(words), "unique_words": len(set(words))}\n',
}
print("----- TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION -----")
with tempfile.TemporaryDirectory(prefix="ai_lab_experiment_12_") as temp:
    output_dir = Path(temp) / "generated_technical_content"
    output_dir.mkdir()
    for _, row in df.iterrows():
        topic = row["Topic"]
        stem = row["Task_ID"].lower()
        explanation = (f"Topic: {topic}\nAudience: {row['Audience']}\nTask: {row['Task_Description']}\n"
                       f"Requirements: {row['Requirements']}\nApproach: validate inputs, process data and present a clear result.")
        (output_dir / f"{stem}.py").write_text(templates[topic], encoding="utf-8")
        (output_dir / f"{stem}_notes.txt").write_text(explanation, encoding="utf-8")
        print(f"\nTask ID: {row['Task_ID']} | Topic: {topic}")
        print(explanation)
        print("Saved:", f"{stem}.py", "and", f"{stem}_notes.txt")
    print("\nTotal generated files:", len(list(output_dir.iterdir())))
print("Template-based generation completed. No external LLM is called.")
