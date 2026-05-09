from typing import List
from models.student import Student

class ConsoleView:
    def show_menu(self):
        print("\n=== Student Manager (MVC - Console) ===")
        print("1. List students")
        print("2. Add student")
        print("3. Update student")
        print("4. Delete student")
        print("5. View student")
        print("0. Exit")

    def list_students(self, students: List[Student]):
        if not students:
            print("No students found.")
            return
        print("\nID | Name | Age | Major")
        print("---+------+-----+------")
        for s in students:
            print(f"{s.id} | {s.name} | {s.age} | {s.major}")

    def prompt_new_student(self):
        name = input("Name: ")
        age = int(input("Age: "))
        major = input("Major: ")
        return {"name": name, "age": age, "major": major}

    def prompt_update_student(self):
        id = int(input("Student ID: "))
        name = input("New name (leave blank to keep): ")
        age = input("New age (leave blank to keep): ")
        major = input("New major (leave blank to keep): ")
        data = {}
        if name:
            data["name"] = name
        if age:
            data["age"] = int(age)
        if major:
            data["major"] = major
        return id, data

    def prompt_student_id(self):
        return int(input("Student ID: "))

    def show_message(self, msg: str):
        print(msg)

    def show_student(self, student: Student):
        if not student:
            print("Student not found")
            return
        print(f"\nID: {student.id}\nName: {student.name}\nAge: {student.age}\nMajor: {student.major}")
