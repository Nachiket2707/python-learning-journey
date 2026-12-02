"""Complete reference solution for the managed student-file exam brief."""


from contextlib import contextmanager
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory


class ManagedFile:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, self.mode, encoding="utf-8")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()
        return False


@contextmanager
def activity_logger(activity):
    print(f"Starting: {activity}")
    try:
        yield
    finally:
        print(f"Finished: {activity}")


def process_records(folder):
    csv_path = folder / "students.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "marks"])
        writer.writeheader()
        writer.writerows([
            {"name": "Alex", "marks": "85"},
            {"name": "Priya", "marks": "90"},
        ])
    with csv_path.open("r", newline="", encoding="utf-8") as file:
        records = [
            {"name": row["name"], "marks": int(row["marks"])}
            for row in csv.DictReader(file)
        ]
    json_path = folder / "students.json"
    with json_path.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=2)
    with json_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    with TemporaryDirectory() as temporary_folder:
        folder = Path(temporary_folder)
        marks_path = folder / "marks.txt"
        with activity_logger("Report generation"):
            with ManagedFile(marks_path, "w") as file:
                file.write("Alex: 85\n")
            with ManagedFile(marks_path, "a") as file:
                file.write("Priya: 90\n")
            with ManagedFile(marks_path, "r") as file:
                print(file.read(), end="")
        manager = ManagedFile(marks_path, "r")
        try:
            with manager:
                raise ValueError("Test exception")
        except ValueError:
            print("Exception propagated")
        print("File closed:", manager.file.closed)
        with marks_path.open("r", encoding="utf-8") as source:
            with (folder / "copy.txt").open("w", encoding="utf-8") as destination:
                destination.write(source.read())
        print("Copy matches:", (folder / "copy.txt").read_text(encoding="utf-8") == marks_path.read_text(encoding="utf-8"))
        print("Structured records:", process_records(folder))


if __name__ == "__main__":
    main()
