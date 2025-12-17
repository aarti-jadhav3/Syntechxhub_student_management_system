from student import Student
from manager import StudentManager

manager = StudentManager()

def menu():
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Update Student")
    print("3. Delete Student")
    print("4. List Students")
    print("5. Exit")

while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        sid = input("ID: ")
        name = input("Name: ")
        age = input("Age: ")
        grade = input("Grade: ")
        student = Student(sid, name, age, grade)
        manager.add_student(student)

    elif choice == "2":
        sid = input("Enter Student ID: ")
        name = input("New Name: ")
        age = input("New Age: ")
        grade = input("New Grade: ")
        manager.update_student(sid, name, age, grade)

    elif choice == "3":
        sid = input("Enter Student ID: ")
        manager.delete_student(sid)

    elif choice == "4":
        manager.list_students()

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice")
