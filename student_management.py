class Student:
    def __init__(self,sid,name,marks):
        self.sid = sid
        self.name = name
        self.marks = marks
        
    def display(self):
        print("ID:",self.sid)
        print("Name:",self.name)
        print("Marks:",self.marks)

class StudentManager:
    def __init__(self):
        self.students = []
        
    def add_student(self,sid,name,marks):
        student = Student(sid, name, marks)
        self.students.append(student)
        print("Student added successfully")
        
    def view_students(self):
        if not self.students:
            print("No students found")
            return
        for student in self.students:
            student.display()
            print("-----------")
            
    def find_student(self,sid):
        for student in self.students:
            if student.sid == sid:
               student.display()
               return
        print("student not found")
        
    def update_marks(self,sid,new_marks):
        for student in self.students:
            if student.sid == sid:
                student.marks = new_marks
                print("Marks updated successfully")
                return
        print("student not found")
        
    def delete_student(self,sid):
        for student in self.students:
            if student.sid == sid:
                self.students.remove(student)
                print("student deleted succesfully")
                return
        print("student not found")
        
manager = StudentManager()

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Find Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice (1-6):")

    if choice == "1":
        sid = int(input("Enter student ID:"))
        name = input("Enter student name:")
        marks = int(input("Enter the marks: "))
        manager.add_student(sid,name,marks)

    elif choice == "2":
        manager.view_students()

    elif choice == "3":
        sid = int(input("Enter Student ID to search: "))
        manager.find_student(sid)

    elif choice == "4":
        sid = int(input("Enter student ID:"))
        marks = int(input("Enter the new marks:"))
        manager.update_marks(sid, marks)

    elif choice == "5":
        sid = int(input("Enter Student ID to delete: "))
        manager.delete_student(sid)
    
    elif choice == "6":
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")