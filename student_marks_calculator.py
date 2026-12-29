def get_mark(subject):
    while True:
        try:
            mark = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "F"


def main():
    print("Student Marks Calculator")
    print("-" * 24)

    name = input("Enter student name: ").strip()
    if not name:
        name = "Student"

    subjects = ["Math", "Science", "English"]
    marks = [get_mark(subject) for subject in subjects]

    total = sum(marks)
    percentage = total / len(subjects)
    grade = get_grade(percentage)
    status = "PASS" if all(mark >= 40 for mark in marks) else "FAIL"

    print("\nStudent Result")
    print("-" * 24)
    print(f"Name: {name}")
    for subject, mark in zip(subjects, marks):
        print(f"{subject}: {mark:g}")
    print(f"Total: {total:g} / {len(subjects) * 100}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")
    print(f"Status: {status}")


if __name__ == "__main__":
    main()
