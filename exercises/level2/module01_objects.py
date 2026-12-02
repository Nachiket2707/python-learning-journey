"""Illustrative reference example for classes and objects."""


class Student:
    school = "Python Academy"

    def __init__(self, name, marks):
        self.name = name
        self.marks = list(marks)

    def total(self):
        return sum(self.marks)

    def average(self):
        return self.total() / len(self.marks) if self.marks else 0.0

    def is_passed(self):
        return bool(self.marks) and all(mark >= 40 for mark in self.marks)


def main():
    student = Student("Alex", [85, 90, 78])
    print(f"Student: {student.name}")
    print(f"Total: {student.total()}")
    print(f"Average: {student.average():.2f}")
    print(f"Passed: {student.is_passed()}")


if __name__ == "__main__":
    main()
