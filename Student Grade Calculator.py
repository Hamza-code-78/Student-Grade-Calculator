# ==========================================
#       STUDENT GRADE CALCULATOR
# ==========================================

print("=" * 45)
print("        STUDENT GRADE CALCULATOR")
print("=" * 45)

# Get student information
student_name = input("Enter student name: ")

# Get number of subjects
num_subjects = int(input("Enter number of subjects: "))

marks = []
total_marks = 0

# Enter marks for each subject
for i in range(num_subjects):
    print(f"\nSubject {i + 1}")
    
    subject_name = input("Enter subject name: ")
    mark = float(input(f"Enter marks for {subject_name} (out of 100): "))

    # Validate marks
    while mark < 0 or mark > 100:
        print("Invalid marks! Please enter marks between 0 and 100.")
        mark = float(input(f"Enter marks for {subject_name}: "))

    marks.append((subject_name, mark))
    total_marks += mark


# Calculate percentage
maximum_marks = num_subjects * 100
percentage = (total_marks / maximum_marks) * 100


# Calculate grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"


# Determine pass/fail
if percentage >= 50:
    result = "PASS"
else:
    result = "FAIL"


# Display result
print("\n")
print("=" * 45)
print("              STUDENT RESULT")
print("=" * 45)

print(f"Student Name : {student_name}")
print("-" * 45)

print("Subject Marks:")

for subject_name, mark in marks:
    print(f"{subject_name:<25} {mark:>6.2f}")

print("-" * 45)
print(f"Total Marks  : {total_marks:.2f} / {maximum_marks}")
print(f"Percentage   : {percentage:.2f}%")
print(f"Grade        : {grade}")
print(f"Result       : {result}")

print("=" * 45)
print("        Thank you for using the calculator!")
print("=" * 45)