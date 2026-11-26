class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email
        self.age = age
        self.department = department

    def get_email(self):
        return self.__email

    def display_info(self):
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Email:", self.get_email())
        print("Age:", self.age)
        print("Department:", self.department)
        print("Student Type:", self.get_student_type())

    def calculate_result(self, *marks):
        if len(marks) == 0:
            return 0

        total = sum(marks)
        average = total / len(marks)

        return average

    def get_student_type(self):
        return "General Student"


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester

    def get_student_type(self):
        return "Undergraduate Student"

    def display_info(self):
        super().display_info()
        print("Semester:", self.semester)


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic

    def get_student_type(self):
        return "Graduate Student"

    def display_info(self):
        super().display_info()
        print("Research Topic:", self.research_topic)


student1 = UndergraduateStudent(
    "Rahim",
    "101",
    "rahim@gmail.com",
    21,
    "Computer Science",
    "4th Semester"
)

student2 = GraduateStudent(
    "Karim",
    "102",
    "karim@gmail.com",
    25,
    "Computer Science",
    "Artificial Intelligence"
)


print("===== Undergraduate Student =====")
student1.display_info()
print("Result:", student1.calculate_result(80, 85, 90))

print("\n===== Graduate Student =====")
student2.display_info()
print("Result:", student2.calculate_result(85, 90, 95, 80))
