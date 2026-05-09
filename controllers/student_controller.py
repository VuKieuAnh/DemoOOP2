from models.repository import StudentRepository
from models.student import Student
from views.console_view import ConsoleView

class StudentController:
    def __init__(self, repo: StudentRepository, view: ConsoleView):
        self.repo = repo
        self.view = view

    def list(self):
        students = self.repo.all()
        self.view.list_students(students)

    def add(self):
        data = self.view.prompt_new_student()
        students = self.repo.all()
        new_id = max([s.id for s in students], default=0) + 1
        student = Student(id=new_id, **data)
        self.repo.add(student)
        self.view.show_message(f"Added student with ID {new_id}")

    def update(self):
        student_id, data = self.view.prompt_update_student()
        ok = self.repo.update(student_id, **data)
        if ok:
            self.view.show_message("Updated successfully")
        else:
            self.view.show_message("Student not found")

    def delete(self):
        student_id = self.view.prompt_student_id()
        ok = self.repo.delete(student_id)
        if ok:
            self.view.show_message("Deleted")
        else:
            self.view.show_message("Student not found")

    def view_student(self):
        student_id = self.view.prompt_student_id()
        student = self.repo.find(student_id)
        self.view.show_student(student)
