students = [
    {"roll": 101, "name": "Ameet", "branch": "CSE", "marks": (78, 67, 89)},
    {"roll": 102, "name": "Riyaa", "branch": "CSE", "marks": (88, 91, 76)},
    {"roll": 103, "name": "Suman", "branch": "ECE", "marks": (92, 81, 74)},
    {"roll": 104, "name": "Priya", "branch": "EEE", "marks": (65, 69, 72)},
    {"roll": 105, "name": "Kunal", "branch": "CSE", "marks": (91, 73, 84)},
    {"roll": 106, "name": "Meera", "branch": "MEE", "marks": (58, 82, 55)},
    {"roll": 107, "name": "Ameet", "branch": "CSE", "marks": (78, 67, 89)},
    {"roll": 108, "name": "Diyaa", "branch": "EEE", "marks": (85, 81, 76)},
    {"roll": 109, "name": "Rohan", "branch": "ECE", "marks": (37, 87, 70)},
    {"roll": 110, "name": "Sriya", "branch": "EEE", "marks": (65, 66, 72)},
    {"roll": 111, "name": "Kusal", "branch": "MEE", "marks": (88, 73, 84)},
    {"roll": 112, "name": "Manoj", "branch": "MEE", "marks": (78, 73, 65)},
    {"roll": 113, "name": "Anita", "branch": "CSE", "marks": (72, 80, 91)},
    {"roll": 114, "name": "Deepa", "branch": "EEE", "marks": (83, 79, 68)},
    {"roll": 115, "name": "Rahul", "branch": "ECE", "marks": (45, 90, 66)},
    {"roll": 116, "name": "Sneha", "branch": "EEE", "marks": (70, 64, 77)},
    {"roll": 117, "name": "Kamal", "branch": "MEE", "marks": (81, 70, 86)},
    {"roll": 118, "name": "Mohan", "branch": "MEE", "marks": (74, 77, 62)},
    {"roll": 119, "name": "Dipti", "branch": "EEE", "marks": (89, 84, 73)},
    {"roll": 120, "name": "Rohit", "branch": "ECE", "marks": (41, 85, 75)},
    {"roll": 121, "name": "Sreya", "branch": "EEE", "marks": (68, 61, 79)},
    {"roll": 122, "name": "Gujan", "branch": "MEE", "marks": (86, 69, 82)},
    {"roll": 123, "name": "Mohit", "branch": "MEE", "marks": (80, 75, 60)}
]


def grade_for(percentage):
    if percentage >= 90:
        return "O"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 40:
        return "P"
    return "F"


def calculate_result(student):
    total = sum(student["marks"])
    percentage = total / 3
    student["total"] = total
    student["percentage"] = percentage
    student["grade"] = grade_for(percentage)


def find_student(roll):
    for student in students:
        if student["roll"] == roll:
            return student
    return None


def manual_descending(records):
    result = list(records)
    for index in range(len(result) - 1):
        largest = index
        for candidate in range(index + 1, len(result)):
            if result[candidate]["percentage"] > result[largest]["percentage"]:
                largest = candidate
        result[index], result[largest] = result[largest], result[index]
    return result


def ask_integer(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def ask_grade(prompt):
    valid_grades = {"O", "A", "B", "C", "P", "F"}
    while True:
        grade = input(prompt).strip().upper()
        if grade in valid_grades:
            return grade
        print("Invalid grade. Enter one of O, A, B, C, P, or F.")


def display_student(student):
    print(
        f"Roll: {student['roll']}, Name: {student['name']}, "
        f"Branch: {student['branch']}, Marks: {student['marks']}, "
        f"Total: {student['total']}, Percentage: {student['percentage']:.2f}%, "
        f"Grade: {student['grade']}"
    )


# Task 2: calculate totals, percentages, and grades.
for student in students:
    calculate_result(student)


print("=" * 80)
print("TASK 1 - BASIC DISPLAY")
print("=" * 80)

print("1. Number of student records:", len(students))

student_names = []
for student in students:
    student_names.append(student["name"])
print("2. Student names:", student_names)

roll_numbers = tuple(student["roll"] for student in students)
print("3. Roll numbers:", roll_numbers)


print("\n" + "=" * 80)
print("TASK 2 - AUGMENT DATASET USING GRADES")
print("=" * 80)

print("1-2. Totals, percentages, and grades have been added to every student.")
for student in students:
    print(
        f"{student['roll']}: {student['name']} -> "
        f"Total={student['total']}, Percentage={student['percentage']:.2f}%, "
        f"Grade={student['grade']}"
    )

roll_for_grade = ask_integer("\n3. Enter a roll number to view its grade: ")
selected = find_student(roll_for_grade)
if selected is None:
    print("Not Found")
else:
    print(f"Grade for roll {roll_for_grade}: {selected['grade']}")

requested_grade = ask_grade(
    "\n4. Enter a grade (O/A/B/C/P/F) to list matching students: "
)
print(f"Students with grade {requested_grade}:")
grade_matches = [
    student for student in students if student["grade"] == requested_grade
]
if grade_matches:
    for student in grade_matches:
        print(f"- {student['name']} (Roll {student['roll']})")
else:
    print("No students found.")


print("\n" + "=" * 80)
print("TASK 3 - BRANCH ANALYSIS USING SETS")
print("=" * 80)

unique_branches = set()
branch_counts = {}
branch_rolls = {}
branch_order = []

for student in students:
    branch = student["branch"]
    unique_branches.add(branch)
    if branch not in branch_order:
        branch_order.append(branch)
    branch_counts[branch] = branch_counts.get(branch, 0) + 1
    branch_rolls.setdefault(branch, set()).add(student["roll"])

print("1. Unique branches:", unique_branches)
print("2. Branch-wise student counts:", branch_counts)
print("3. Branch-wise roll-number sets:")
for branch in branch_order:
    print(f"{branch}: {branch_rolls[branch]}")


print("\n" + "=" * 80)
print("TASK 4 - TOPPERS AND RANKING")
print("=" * 80)

overall_topper = manual_descending(students)[0]
print("1. Overall topper:")
display_student(overall_topper)

print("\n2. Branch-wise toppers:")
branch_toppers = {}
for branch in unique_branches:
    branch_students = [
        student for student in students if student["branch"] == branch
    ]
    branch_toppers[branch] = manual_descending(branch_students)[0]
    print(f"{branch}:")
    display_student(branch_toppers[branch])

ranking_before_correction = manual_descending(students)
top_ten_names = [student["name"] for student in ranking_before_correction[:10]]
print("\n3. Top 10 names (manual descending selection sort):")
print(top_ten_names)

roll_for_details = ask_integer("\n4. Enter a roll number for complete details: ")
selected = find_student(roll_for_details)
if selected is None:
    print("Not Found")
else:
    display_student(selected)


print("\n" + "=" * 80)
print("TASK 5 - DATA CORRECTION")
print("=" * 80)

correction_marks = {
    104: (70, 75, 80),
    106: (92, 97, 97)
}

print("Applying corrections...")
for roll, corrected_marks in correction_marks.items():
    student = find_student(roll)
    if student is None:
        print(f"Roll {roll}: Not Found")
        continue
    student["marks"] = corrected_marks
    calculate_result(student)
    print(
        f"Roll {roll}: marks={student['marks']}, total={student['total']}, "
        f"percentage={student['percentage']:.2f}%, grade={student['grade']}"
    )

ranking_after_correction = manual_descending(students)
top_ten_before = [student["roll"] for student in ranking_before_correction[:10]]
top_ten_after = [student["roll"] for student in ranking_after_correction[:10]]
ranking_changed = top_ten_before != top_ten_after
print("\n3. Did the top-10 ranking change?", "Yes" if ranking_changed else "No")
print("Top 10 rolls before correction:", top_ten_before)
print("Top 10 rolls after correction: ", top_ten_after)

branch_toppers = {}
for branch in unique_branches:
    branch_students = [
        student for student in students if student["branch"] == branch
    ]
    branch_toppers[branch] = manual_descending(branch_students)[0]


print("\n" + "=" * 80)
print("TASK 6 - DICTIONARY-BASED REPORT")
print("=" * 80)

report = {
    "total_students": len(students),
    "branches": branch_counts,
    "toppers": {
        "overall": ranking_after_correction[0]["name"],
        "CSE": branch_toppers["CSE"]["name"],
        "ECE": branch_toppers["ECE"]["name"],
        "EEE": branch_toppers["EEE"]["name"],
        "MEE": branch_toppers["MEE"]["name"]
    }
}

print("Student Result Report")
print("-" * 40)
print(f"Total students: {report['total_students']}")
print("Branch counts:")
for branch, count in report["branches"].items():
    print(f"  {branch}: {count}")
print("Toppers:")
for category, name in report["toppers"].items():
    print(f"  {category}: {name}")


print("\n" + "=" * 80)
print("TASK 7 - DISPLAY REQUIRED DATA STRUCTURES")
print("=" * 80)

student_tuples = [
    (student["roll"], student["name"], student["total"], student["percentage"])
    for student in students
]
print("1. List of tuples (roll, name, total, percentage):")
print(student_tuples)

roll_percentage_dict = {
    student["roll"]: student["percentage"] for student in students
}
print("\n2. Roll-to-percentage dictionary:")
print(roll_percentage_dict)

high_scorers = {
    student["roll"] for student in students if student["percentage"] >= 75
}
print("\n3. Set of roll numbers scoring at least 75%:")
print(high_scorers)
