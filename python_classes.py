class Employee:
    def __init__(self, name, hourly_rate):
        self.name = name
        self.hourly_rate = hourly_rate

    def calculate_salary(self, hours_worked):
        return self.hourly_rate * hours_worked

# Example usage
employee1 = Employee("Alice", 15)
salary = employee1.calculate_salary(40)
print(f"{employee1.name} earned ${salary} for working 40 hours.")
