"""Complete reference version of the session's student-performance exam exercise."""


from functools import reduce


def summarize_students(students):
    active = list(filter(lambda student: student["active"], students))
    averages = dict(map(
        lambda student: (
            student["name"],
            sum(student["marks"]) / len(student["marks"]) if student["marks"] else 0.0,
        ),
        active,
    ))
    all_marks = [mark for student in active for mark in student["marks"]]
    total = reduce(lambda accumulated, mark: accumulated + mark, all_marks, 0)
    passing = {name: average for name, average in averages.items() if average >= 60}
    unique_marks = sorted({mark for mark in all_marks})
    return active, averages, all_marks, total, passing, unique_marks


def main():
    students = [
        {"name": "Alex", "active": True, "marks": [80, 90, 70]},
        {"name": "Rahul", "active": False, "marks": [40, 50, 60]},
        {"name": "Priya", "active": True, "marks": [90, 95, 85]},
        {"name": "Mira", "active": True, "marks": [30, 40, 50]},
    ]
    active, averages, all_marks, total, passing, unique_marks = summarize_students(students)
    print("Active students:", [student["name"] for student in active])
    print("Averages:", averages)
    print("All marks:", all_marks)
    print("Total marks:", total)
    print("Passing students:", passing)
    print("Unique marks:", unique_marks)


if __name__ == "__main__":
    main()
