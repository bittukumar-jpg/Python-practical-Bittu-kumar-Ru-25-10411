# Name: Bittu Kumar
# ERP: Ru=25-10411
# Unit: 1
# Question Number: 1.3
# Immutable Student Gradebook Analytics

def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"


students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1}: ")) for j in range(4))
    students.append((roll, name, marks))

# Store the final collection as a tuple of tuples.
students = tuple(students)
results = []

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    grade = get_grade(percentage)
    results.append((roll, name, marks, total, percentage, grade))

print("\n--- STUDENT RESULTS ---")
for roll, name, marks, total, percentage, grade in results:
    print(f"{roll} | {name} | Total: {total:.1f}/400 | "
          f"Percentage: {percentage:.2f}% | Grade: {grade}")

topper = max(results, key=lambda item: item[4])
lowest = min(results, key=lambda item: item[4])
print("\nClass topper:", topper[1], f"({topper[4]:.2f}%)")
print("Lowest scorer:", lowest[1], f"({lowest[4]:.2f}%)")

averages = [sum(student[2][subject] for student in students) / n for subject in range(4)]
for i, average in enumerate(averages, start=1):
    print(f"Subject {i} average: {average:.2f}")

passed_all = sum(all(mark >= 40 for mark in student[2]) for student in students)
print("Students passing all subjects:", passed_all)

ranked_names = tuple(item[1] for item in sorted(results, key=lambda item: item[4], reverse=True))
print("Ranked student names:", ranked_names)
