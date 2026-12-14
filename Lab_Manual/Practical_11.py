# Practical - 11 - Mini Projects


# Theory: 

# Objective: combine everything you learned into one working program. Choose one project and build 

# it in small steps; run the program after every step. 

# Project choices are listed in the Appendix. The steps below follow the Student Result Manager.

# 1 Make a Student class with name, roll_no and marks, and a grade() method.
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
    def grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 80:
            return "B"
        elif self.marks >= 70:
            return "C"
        elif self.marks >= 60:
            return "D"
        elif self.marks >= 50:
            return "E"
        else:
            return "F"

# 2 Keep all students in a list. Write functions add_student(), show_all() and find_topper().
students = []

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter student roll_no: ")
    marks = input("Enter student marks: ")
    student = Student(name, roll_no, marks)
    students.append(student)
    return "Student added successfully"

def show_all():
    for e in students:
        print(e.name, e.roll_no, e.marks, sep=", ")
    return

def find_topper():
    topper = max(students, key=lambda st: st.marks)
    return f"{topper.name}, {topper.roll_no}, {topper.marks}"

# 4 Save the students to results.txt on exit and load them again when the program starts.   
def save_result():
    file = "Lab_Manual/results.txt"
    with open(file, 'a') as f:
        for st in students:
            f.write(f"{st.name}, {st.roll_no}, {st.marks}\n")

# 3 Show a menu inside a while True: loop: 1 Add, 2 Show all,  3 Topper, 4 Save and exit.   
while True:
    print("1. Add Student\n" \
    "2. Show All\n" \
    "3. Topper\n" \
    "4. Save\n" \
    "5. Exit\n")
    try:
        user_input = input("Enter a number 1, 2, 3, 4, 5: ")
        if user_input == "1":
            add_student()
        elif user_input == "2":
            show_all()
        elif user_input == "3":
            print(find_topper())
        elif user_input == "4":
            save_result()
        elif user_input == "5":
            break
        else:
            print("Wrong input try again")
    except:
        print("Wrong input")


# 5 Protect the program: handle a wrong menu choice, non numeric marks and a missing file. 