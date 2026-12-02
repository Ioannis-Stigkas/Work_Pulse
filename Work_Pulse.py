print("Welcome to Work Pulse!")
print("Select your choice!")

print("choice 1: Add employee")
print("choice 2: View employee List")
print("choice 3:Exit")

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
        age =input("Enter employee age: ").strip()
    age = int(age)
    while age < 18 or age > 100:
        print("Invalid age!")
        age =input("Enter employee age: ").strip()
        age = int(age)

    employee_id = input("Enter employee ID: ").strip()
    while not employee_id.isdigit():
        print("Please enter a valid employee ID!")
        employee_id = input("Enter employee ID: ").strip()

    jobtitle = input("Enter employee job title: ").strip()
    while jobtitle == "":
        print("Please enter a valid job title!")
        jobtitle = input("Enter employee job title: ").strip()
    print("employee added successfully!")

elif choice == '2':
    print("Employee List")
    print("first Name\tlastname\tjob title")

elif choice == '3':
    print("See you next time!Shutting down the program!")
    exit()

else:
    print("Invalid choice!Please select a valid choice!")


