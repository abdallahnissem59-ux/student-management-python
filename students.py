students = []


def add_student():
    sid = int(input("Student id: "))
    name = input("Student name: ")
    grade = float(input("Grade: "))
    students.append({"id": sid, "name": name, "grade": grade})
    print("Student added")


def show_students():
    if len(students) == 0:
        print("No students yet")
        return
    for s in students:
        print(s["id"], s["name"], s["grade"])


def find_student():
    sid = int(input("Student id: "))
    for s in students:
        if s["id"] == sid:
            print(s["id"], s["name"], s["grade"])
            return
    print("Student not found")


def delete_student():
    sid = int(input("Student id: "))
    for s in students:
        if s["id"] == sid:
            students.remove(s)
            print("Student deleted")
            return
    print("Student not found")


def average_grade():
    if len(students) == 0:
        print("No students yet")
        return
    total = 0
    for s in students:
        total = total + s["grade"]
    print("Average grade:", total / len(students))


def top_student():
    if len(students) == 0:
        print("No students yet")
        return
    best = students[0]
    for s in students:
        if s["grade"] > best["grade"]:
            best = s
    print("Top student:", best["name"], best["grade"])


while True:
    print()
    print("1 Add student")
    print("2 Show all students")
    print("3 Search by id")
    print("4 Delete student")
    print("5 Average grade")
    print("6 Top student")
    print("7 Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        find_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        average_grade()
    elif choice == "6":
        top_student()
    elif choice == "7":
        break
    else:
        print("Wrong choice")
