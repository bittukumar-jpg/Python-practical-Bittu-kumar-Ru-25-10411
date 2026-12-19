# Name: Bittu Kumar
# ERP: Ru=25-10411
# Unit: 5
# Question Number: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

students = [
    ("Aarav", 78, 82, 75, 88, 80),
    ("Diya", 91, 89, 94, 90, 92),
    ("Kabir", 65, 70, 68, 72, 66),
    ("Anaya", 85, 80, 87, 83, 86),
    ("Vivaan", 55, 60, 58, 62, 57),
    ("Isha", 96, 93, 95, 97, 94),
    ("Reyansh", 72, 75, 70, 68, 74),
    ("Saanvi", 88, 86, 90, 85, 89),
    ("Arjun", 43, 48, 45, 50, 46),
    ("Myra", 81, 84, 79, 82, 80),
    ("Advik", 67, 64, 70, 66, 68),
    ("Kiara", 92, 95, 91, 94, 93),
    ("Ishaan", 59, 56, 61, 58, 60),
    ("Aadhya", 76, 79, 74, 77, 75),
    ("Krish", 84, 82, 80, 86, 83),
    ("Pari", 48, 52, 50, 46, 49),
    ("Rudra", 90, 88, 92, 89, 91),
    ("Tara", 70, 73, 71, 69, 72),
    ("Dev", 62, 65, 60, 64, 63),
    ("Meera", 87, 90, 85, 88, 86)
]
columns = ["Name", "Python", "SQL", "Maths", "Statistics", "Computer"]
df = pd.DataFrame(students, columns=columns)
subjects = columns[1:]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def grade(percent):
    if percent >= 90:
        return "A"
    elif percent >= 75:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
print("--- STUDENT PERFORMANCE ---")
print(df.to_string(index=False))
print("\nSubject averages:")
print(df[subjects].mean())

grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
os.makedirs("charts", exist_ok=True)

# 1. Bar chart: average marks in each subject.
averages = df[subjects].mean()
plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, averages, label="Average marks")
plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average marks")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("charts/subject_averages.png", dpi=300)
plt.close()

# 2. Pie chart: grade distribution.
plt.figure(figsize=(7, 7))
explode = [0.1 if count == grade_counts.max() and count > 0 else 0 for count in grade_counts]
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        explode=explode, startangle=90)
plt.title("Student Grade Distribution")
plt.legend(grade_counts.index, title="Grades")
plt.tight_layout()
plt.savefig("charts/grade_distribution.png", dpi=300)
plt.close()

# 3. Histogram: overall percentage distribution.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("charts/percentage_histogram.png", dpi=300)
plt.close()

df.to_csv("student_performance.csv", index=False)
print("\nSaved student_performance.csv and three PNG charts in charts/.")
