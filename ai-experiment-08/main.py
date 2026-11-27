"""Experiment 8: Student data cleaning, EDA and charts."""
import numpy as np
import pandas as pd

# Embedded sample rows keep this adapted version self-contained (manual source: 22 rows).
rows = [
    ["S101", "Aarav", "CSE", 92, 88, 91], ["S102", "Diya", "ECE", 85, 76, 82],
    ["S103", "Kavin", "CSE", 78, 81, 79], ["S104", "Meera", "IT", 96, 93, 95],
    ["S105", "Arjun", "ECE", np.nan, 72, 75], ["S106", "Nila", "CSE", 88, 81, 86],
    ["S107", "Rohan", "IT", 74, 69, 71], ["S108", "Ishita", "CSE", 91, 90, 83],
    ["S109", "Vikram", "ECE", 67, 73, 70], ["S110", "Ananya", "IT", 83, 85, 88],
    ["S111", "Kabir", "CSE", 89, 87, 90], ["S112", "Tara", "ECE", 81, 74, 76],
    ["S113", "Dev", "IT", 86, 82, 84], ["S114", "Maya", np.nan, 79, 77, 80],
    ["S115", "Neil", "CSE", 94, 96, 98], ["S116", "Sara", "ECE", 85, 81, 83],
    ["S117", "Om", "IT", np.nan, 68, 72], ["S118", "Asha", "CSE", 90, 84, 89],
    ["S119", "Rehan", "ECE", 76, 75, 77], ["S120", "Leela", "IT", 88, 86, 87],
    ["S106", "Nila", "CSE", 88, 81, 86], ["S122", "Eshan", "CSE", np.nan, np.nan, np.nan],
]
columns = ["Student_ID", "Name", "Department", "Attendance_Percentage", "Assignment_Score", "Exam_Score"]
df = pd.DataFrame(rows, columns=columns)
print("----- ORIGINAL DATASET -----")
print(df.head().to_string(index=True))
print("\nDataset Shape:", df.shape)
print("\n----- MISSING VALUES -----")
print(df.isnull().sum())
print("Duplicate Records:", df.duplicated().sum())
num_cols = df.select_dtypes(include=np.number).columns
for col in num_cols:
    df[col] = df[col].fillna(df[col].median())
cat_cols = df.select_dtypes(include="object").columns
for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])
df = df.drop_duplicates().copy()
df["Average_Score"] = df[["Assignment_Score", "Exam_Score"]].mean(axis=1)
df["Performance"] = pd.cut(df["Average_Score"], bins=[-1, 50, 70, 85, 100],
                           labels=["Needs Improvement", "Average", "Good", "Excellent"])
print("\n----- CLEANED DATASET -----")
print(df.head(10).to_string(index=True))
print("\nCleaned Dataset Shape:", df.shape)
print("\n----- STATISTICAL SUMMARY -----")
print(df.describe().round(2).to_string())
dept_analysis = df.groupby("Department", observed=False)["Exam_Score"].mean()
print("\n----- DEPARTMENT-WISE AVERAGE -----")
print(dept_analysis.round(2))
print("\n----- PERFORMANCE DISTRIBUTION -----")
print(df["Performance"].value_counts())
try:
    import matplotlib.pyplot as plt
    dept_analysis.plot(kind="bar", title="Department-wise Average Exam Score", color="skyblue")
    plt.tight_layout()
    plt.show()
    df["Performance"].value_counts().plot(kind="bar", title="Student Performance Distribution", color="orange")
    plt.tight_layout()
    plt.show()
    print("\nData Cleaning and EDA Completed Successfully!")
except ImportError:
    print("\nCharts skipped: install matplotlib to display visualizations.")
    print("Data Cleaning and EDA Completed Successfully!")
