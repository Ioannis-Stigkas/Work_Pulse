
from database import add_employee, view_employees
employees = []

while True:
    print("Welcome to Work Pulse!")
    print("Select your choice!")

    print("choice 1: Add employee")
    print("choice 2: View employee List")
    print("choice 3: Exit")

    choice = input("Enter your Choice: ")

    if choice == '1':
        firstname = input("Enter employee first name: ").strip()
        while not firstname.isalpha():
            print("Please enter a valid first name!")
            firstname = input("Enter employee first name: ").strip()

        lastname = input("Enter employee last name: ").strip()
        while not lastname.isalpha():
            print("Please enter a valid last name!")
            lastname = input("Enter employee last name: ").strip()

        age = input("Enter employee age: ").strip()
        while not age.isdigit():
            print("Please enter a valid age!")
            age = input("Enter employee age: ").strip()

        age = int(age)

        while age < 18 or age > 100:
            print("Invalid age!")
            age = input("Enter employee age: ").strip()

            while not age.isdigit():
                print("Please enter a valid age!")
                age = input("Enter employee age: ").strip()

            age = int(age)

        while True:
            employee_id = input("Enter employee ID: ").strip()

            if not employee_id.isdigit():
                print("Please enter a valid employee ID!")
                continue

            duplicate = False

            for employee in employees:
                if employee[3] == employee_id:
                    duplicate = True
                    break

            if duplicate:
                print("Employee ID already exists! Please enter another ID!")
            else:
                break

        jobtitle = input("Enter employee job title: ").strip()
        while jobtitle == "":
            print("Please enter a valid job title!")
            jobtitle = input("Enter employee job title: ").strip()

        add_employee(firstname, lastname, age, employee_id, jobtitle)

        print("Employee added successfully!")

    elif choice == '2':
        print("Employee List")
        employees = view_employees()

        if len(employees) == 0:
            print("No employees found!")
        else:
            print("First Name\tLast Name\tAge\tEmployee ID\tJob Title")

            for employee in employees:
                print(
                    employee[1], "\t",
                    employee[2], "\t",
                    employee[3], "\t",
                    employee[4], "\t",
                    employee[5]
                )

    elif choice == '3':
        print("See you next time! Shutting down the program!")
        break

    
    else:
        print("Invalid choice! Please select a valid choice!")