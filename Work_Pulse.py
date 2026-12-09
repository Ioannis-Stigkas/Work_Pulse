
from database import add_employee, reactivate_employee, search_employee_where, view_employees, employee_id_exists, update_employee, deactivate_employee, view_inactive_employees

employees = []

while True:
    print("Welcome to Work Pulse!")
    print("Select your choice!")
    print("choice 1: Add employee")
    print("choice 2: View employee List")
    print("choice 3: Search employee by ID")
    print("choice 4: Edit employee by ID")
    print("choice 5: Deactivate employee")
    print("choice 6: View inactive employees")
    print("choice 7: Reactivate employee")
    print("choice 8: Exit")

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

            if not len(employee_id) == 2 or not employee_id.isdigit():
                print("Please enter a valid employee ID!")
                continue

            duplicate = employee_id_exists(employee_id)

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
            print(f"{'First Name':<15}{'Last Name':<15}{'Age':<10}{'Employee ID':<15}{'Job Title':<15}")

            for employee in employees:
                print(f"{employee[1]:<15}{employee[2]:<15}{employee[3]:<10}{employee[4]:<15}{employee[5]:<15}")

    elif choice == '3':
        employee_id = input("Enter employee ID to search: ").strip()

        if employee_id.isdigit() and len(employee_id) == 2:
            employee = search_employee_where(employee_id)

            if employee:
                print(f"Employee found: {employee[1]} {employee[2]}, Age: {employee[3]}, Job Title: {employee[5]}")
            else:
                print("Employee not found!")
        else:
            print("Please enter a valid employee ID!")

    elif choice == '4':
        employee_id = input("Enter employee ID to edit: ").strip()

        if employee_id.isdigit() and len(employee_id) == 2:
            employee = search_employee_where(employee_id)

            if employee:
                print(f"Editing Employee: {employee[1]} {employee[2]}, Age: {employee[3]}, Job Title: {employee[5]}")

                firstname = input("Enter new first name (leave blank to keep current): ").strip()
                lastname = input("Enter new last name (leave blank to keep current): ").strip()
                age_input = input("Enter new age (leave blank to keep current): ").strip()
                jobtitle = input("Enter new job title (leave blank to keep current): ").strip()

                firstname = firstname if firstname else employee[1]
                lastname = lastname if lastname else employee[2]

                if age_input.isdigit() and 18 <= int(age_input) <= 100:
                    age = int(age_input)
                else:
                    age = employee[3]

                    if age_input != "":
                        print("Invalid age! Keeping current age.")

                jobtitle = jobtitle if jobtitle else employee[5]

                update_employee(employee_id, firstname, lastname, age, jobtitle)

                print("Employee updated successfully!")

            else:
                print("Employee not found!")

        else:
            print("Please enter a valid employee ID!")

    elif choice == '5':
        employee_id = input("Enter employee ID to deactivate: ").strip()

        if employee_id.isdigit() and len(employee_id) == 2:
            if employee_id_exists(employee_id):
                deactivate_employee(employee_id)
                print("Employee deactivated successfully!")
            else:
                print("Employee not found!")
        else:
            print("Please enter a valid employee ID!")

    elif choice == '6':
        print("Inactive Employee List")
        inactive_employees = view_inactive_employees()

        if len(inactive_employees) == 0:
                    print("No inactive employees found!")

        else:
            for employee in inactive_employees:
                print(f"- {employee[1]} {employee[2]}, Age: {employee[3]}, Job Title: {employee[5]}")

    elif choice == '7':
        employee_id = input("Enter employee ID to reactivate: ").strip()
        inactive_employees = view_inactive_employees()
        if employee_id.isdigit() and len(employee_id) == 2:
            if employee_id in [emp[4] for emp in inactive_employees]:
                reactivate_employee(employee_id)
                print("Employee reactivated successfully!")
            else:
                print("Employee not found!")
        else:
            print("Please enter a valid employee_ID!")                


    elif choice == '8':
        print("See you next time! Shutting down the program!")
        break

    else:
        print("Invalid choice! Please select a valid choice!")
