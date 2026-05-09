from models.repository import StudentRepository
from views.console_view import ConsoleView
from controllers.student_controller import StudentController


def main():
    repo = StudentRepository(storage_file="data/students.json")
    view = ConsoleView()
    controller = StudentController(repo, view)

    while True:
        view.show_menu()
        choice = input("Choose: ")
        if choice == "1":
            controller.list()
        elif choice == "2":
            controller.add()
        elif choice == "3":
            controller.update()
        elif choice == "4":
            controller.delete()
        elif choice == "5":
            controller.view_student()
        elif choice == "0":
            print("Goodbye")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
