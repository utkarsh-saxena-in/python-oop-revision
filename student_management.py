class Student:
    def __init__(self, student_id, name, age, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course

    def display_info(self):
        print(f"ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")
        print("-" * 30)


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        if self.find_student(student.student_id):
            print("Student ID already exists!")
            return

        self.students.append(student)
        print("Student added successfully!")

    def find_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student

        return None

    def display_students(self):
        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.display_info()

    def update_student(self, student_id, new_name, new_age, new_course):
        student = self.find_student(student_id)

        if student is None:
            print("Student not found!")
            return

        student.name = new_name
        student.age = new_age
        student.course = new_course

        print("Student updated successfully!")

    def remove_student(self, student_id):
        student = self.find_student(student_id)

        if student is None:
            print("Student not found!")
            return

        self.students.remove(student)
        print("Student removed successfully!")


# Main program

manager = StudentManager()

student1 = Student(101, "Utkarsh", 18, "Data Science")
student2 = Student(102, "Rahul", 19, "Computer Science")
student3 = Student(103, "Aman", 18, "Artificial Intelligence")

manager.add_student(student1)
manager.add_student(student2)
manager.add_student(student3)

print("\nALL STUDENTS")
manager.display_students()

print("\nSEARCHING FOR STUDENT")
student = manager.find_student(102)

if student:
    student.display_info()

print("\nUPDATING STUDENT")
manager.update_student(
    102,
    "Rahul Sharma",
    20,
    "AI and Machine Learning"
)

print("\nREMOVING STUDENT")
manager.remove_student(103)

print("\nFINAL STUDENT LIST")
manager.display_students()