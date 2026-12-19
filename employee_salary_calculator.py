
class Employee:
    def __init__(self, name, employee_id, basic_salary, bonus, deductions):
        if not name.strip():
            raise ValueError("Employee name cannot be empty.")

        if min(basic_salary, bonus, deductions) < 0:
            raise ValueError("Salary values cannot be negative.")

        self.name = name
        self.employee_id = employee_id
        self.basic_salary = basic_salary
        self.bonus = bonus
        self.deductions = deductions

        if self.calculate_net_salary() < 0:
            raise ValueError("Net salary cannot be negative.")

    def calculate_gross_salary(self):
        return self.basic_salary + self.bonus

    def calculate_net_salary(self):
        return self.calculate_gross_salary() - self.deductions

    def display_details(self):
        print("\n========== EMPLOYEE DETAILS ==========")
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Basic Salary:", self.basic_salary)
        print("Bonus:", self.bonus)
        print("Deductions:", self.deductions)
        print("Gross Salary:", self.calculate_gross_salary())
        print("Net Salary:", self.calculate_net_salary())


class EmployeeManager:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        for existing in self.employees:
            if existing.employee_id == employee.employee_id:
                print("Employee ID already exists!")
                return

        self.employees.append(employee)
        print("Employee added successfully!")

    def find_employee(self, employee_id):
        for employee in self.employees:
            if employee.employee_id == employee_id:
                return employee

        return None

    def display_all_employees(self):
        if not self.employees:
            print("No employees found.")
            return

        for employee in self.employees:
            employee.display_details()



manager = EmployeeManager()

emp1 = Employee("Utkarsh", "EMP101", 30000, 5000, 2000)
emp2 = Employee("Rahul", "EMP102", 25000, 3000, 1000)

manager.add_employee(emp1)
manager.add_employee(emp2)

manager.display_all_employees()

result = manager.find_employee("EMP101")

if result:
    print("\nEmployee found:", result.name)
else:
    print("\nEmployee not found.")
