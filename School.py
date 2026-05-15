# Base class
class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_details(self):
        print(f"Name: {self.name} \nAge: {self.age}")


# Single inheritance
class student(person):
    def __init__(self, name, age, student_id):
        person.__init__(self, name, age)
        self.student_id = student_id

    def show_details(self):
        person.show_details(self)
        print(f"Student ID: {self.student_id}")


# Hierarchical inheritance
class Teacher(person):
    def __init__(self, name, age, subject):
        person.__init__(self, name, age)
        self.subject = subject

    def show_details(self):
        person.show_details(self)
        print(f"Subject: {self.subject}")


# Multilevel inheritance
class Graduate_student(student):
    def __init__(self, name, age, student_id, thesis_topic):
        student.__init__(self, name, age, student_id)
        self.thesis_topic = thesis_topic

    def show_details(self):
        student.show_details(self)
        print(f"Thesis Topic: {self.thesis_topic}")


# Another hierarchical class
class staff(person):
    def __init__(self, name, age, role):
        person.__init__(self, name, age)
        self.role = role

    def show_details(self):
        person.show_details(self)
        print(f"Role: {self.role}")

# Multiple inheritance
class TeachingAssistant(student, Teacher):
    def __init__(self, name, age, student_id, subject, hours):
        student.__init__(self, name, age, student_id)
        Teacher.__init__(self, name, age, subject)
        self.hours = hours

    def show_details(self):
        student.show_details(self)
        print(f"Subject: {self.subject} \nHours: {self.hours}")

# 
# Hybrid inheritance
class Admin(staff):
    def __init__(self, name, age, role, department):
        staff.__init__(self, name, age, role)
        self.department = department

    def show_details(self):
        staff.show_details(self)
        print(f"Department: {self.department}")

# --- Objects ---
print("****** Student Details *****")
obj = student("Nishwa", 18, "E137")
obj.show_details()

print("\n***** Teacher Details *****")
obj_1 = Teacher("John", 40, "Physics")
obj_1.show_details()

print("\n***** Graduate Student Details *****")
obj_2 = Graduate_student("Nishwa", 19, "E137", "Quantum Physics")
obj_2.show_details()

print("\n***** Staff Details *****")
obj_3 = staff("Nithis", 50, "Administrative Officer")
obj_3.show_details()

print("\n***** Teaching Assistant Details *****")
obj_4 = TeachingAssistant("Nishwa", 20, "E137", "Maths", 24)
obj_4.show_details()

print("\n***** Admin Details *****")
obj_4 = Admin("Ragul", 25, "Administrator", "Admissions")
obj_4.show_details()