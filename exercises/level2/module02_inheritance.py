"""Illustrative exam-style reference for inheritance and polymorphism."""


class Employee:
    def __init__(self, name):
        self.name = name

    def pay(self):
        raise NotImplementedError("Subclasses supply the pay calculation")


class SalariedEmployee(Employee):
    def __init__(self, name, monthly_salary):
        super().__init__(name)
        self.monthly_salary = monthly_salary

    def pay(self):
        return self.monthly_salary


class HourlyEmployee(Employee):
    def __init__(self, name, hours, rate):
        super().__init__(name)
        self.hours = hours
        self.rate = rate

    def pay(self):
        return self.hours * self.rate


def main():
    employees = [SalariedEmployee("Alex", 30000), HourlyEmployee("Mira", 20, 500)]
    for employee in employees:
        print(f"{employee.name}: {employee.pay():.2f}")
    print(f"Total: {sum(employee.pay() for employee in employees):.2f}")


if __name__ == "__main__":
    main()
