class Staff:
    def __init__(self, staff_id, name, salary):
        self.staff_id = staff_id
        self.name = name
        self.salary = salary

    def display_info(self):
        print(f"Staff ID: {self.staff_id}")
        print(f"Name: {self.name}")
        print(f"Salary: ₹{self.salary}")


class Teacher(Staff):
    def __init__(self, staff_id, name, salary, subject):
        super().__init__(staff_id, name, salary)
        self.subject = subject

    def display_info(self):
        print("\nTEACHER DETAILS")
        super().display_info()
        print(f"Subject: {self.subject}")


class AdministrativeStaff(Staff):
    def __init__(self, staff_id, name, salary, department):
        super().__init__(staff_id, name, salary)
        self.department = department

    def display_info(self):
        print("\nADMINISTRATIVE STAFF DETAILS")
        super().display_info()
        print(f"Department: {self.department}")


# Creating objects

teacher1 = Teacher(
    101,
    "Mr. Sharma",
    50000,
    "Mathematics"
)

admin1 = AdministrativeStaff(
    201,
    "Mrs. Verma",
    40000,
    "Administration"
)

teacher1.display_info()
admin1.display_info()