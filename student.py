import re

FILE_NAME = "students.txt"


# Email Validation
def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email)


# Add Student
def add_student():
    try:
        name = input("Enter Name: ")

        age = int(input("Enter Age: "))
        if age <= 0:
            raise ValueError("Age must be positive.")

        email = input("Enter Email: ")

        if not validate_email(email):
            raise ValueError("Invalid Email Format!")

        with open(FILE_NAME, "a") as file:
            file.write(f"{name},{age},{email}\n")

        print("Student Added Successfully!")

    except ValueError as e:
        print("Error:", e)


# Delete Student
def delete_student():
    try:
        email = input("Enter Email of Student to Delete: ")

        with open(FILE_NAME, "r") as file:
            records = file.readlines()

        found = False

        with open(FILE_NAME, "w") as file:
            for record in records:
                if email not in record:
                    file.write(record)
                else:
                    found = True

        if found:
            print("Student Deleted Successfully!")
        else:
            print("Student Not Found!")

    except FileNotFoundError:
        print("No student records found.")


# View Students
def view_students():
    try:
        with open(FILE_NAME, "r") as file:
            records = file.readlines()

            if not records:
                print("No Records Found!")
                return

            print("\n----- STUDENT RECORDS -----")
            for record in records:
                name, age, email = record.strip().split(",")
                print(f"Name: {name}")
                print(f"Age : {age}")
                print(f"Email: {email}")
                print("-" * 25)

    except FileNotFoundError:
        print("No student records found.")


# Main Menu
while True:
    print("\n===== STUDENT RECORD MANAGER =====")
    print("1. Add Student")
    print("2. Delete Student")
    print("3. View Students")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        delete_student()

    elif choice == "3":
        view_students()

    elif choice == "4":
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice! Please try again.")