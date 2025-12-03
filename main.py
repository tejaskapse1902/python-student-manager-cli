import json
import os

FILE_PATH = "students.json"

print(" ==== Student Management System ==== ")

def load_data():
    if not os.path.exists(FILE_PATH):
        return []
    with open(FILE_PATH, 'r') as file:
        return json.load(file)

def save_data(data):
    with open(FILE_PATH, 'w') as file:
        json.dump(data, file, indent=4)

def add_student():
    data = load_data()
    student_id = input("Student ID :")
    student_name = input("Student Name :")
    student_course = input("Student Course :")
    student_percentage = input("Student Percentage :")

    new_student = {
            "id" : student_id,
            "name" : student_name,
            "course" : student_course,
            "percentage" : student_percentage,
        }

    data.append(new_student)
    save_data(data)
    print("Student Saved Successfully!")

def view_student():
    data = load_data()
    if not data:
        print("No Students Found!")
        return

    print("==== All Students ====")
    for student in data:
        print(f"ID: {student['id']}, Name: {student['name']}, Course: {student['course']}, Percentage: {student['percentage']}")

def search_student():
    data = load_data()
    student_id = input("Student ID :")
    for student in data:
        if student["id"] == student_id:
            print(student)
            return
    print("Student Not Found!")

def remove_student():
    data = load_data()
    student_id = input("Student ID :")
    updated_data = [x for x in data if x["id"] != student_id]
    if len(updated_data) == len(data):
        print("Student Not Found!")
    else:
        save_data(updated_data)
        print("Student Removed Successfully!")

def update_student():
    data = load_data()
    student_id = input("Student ID :")
    for student in data:
        if student["id"] == student_id:
            student["name"] = input("Student Name :")
            student["course"] = input("Student Course :")
            student["percentage"] = input("Student Percentage :")
            save_data(data)
            print("Student Updated Successfully!")
            return
    print("Student Not Found!")

while True:
    print("Choose operation from here :")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. Search Student")
    print("4. View All Student")
    print("5. Update Student")
    print("6. Exit")

    choose = input("Enter choice here :")

    match(choose):
        case "1": add_student()
        case "2": remove_student()
        case "3": search_student()
        case "4": view_student()
        case "5": update_student()
        case "6": break
        case _: print("Invalid Input!")
