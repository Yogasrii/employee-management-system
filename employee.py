employees = {}

while True:
    print("\n===== Employee Management System =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")
        salary = float(input("Enter Salary: "))

        employees[emp_id] = {
            "name": name,
            "department": department,
            "salary": salary
        }

        print("Employee Added Successfully!")

    elif choice == "2":
        if employees:
            print("\n===== Employee Records =====")
            for emp_id, details in employees.items():
                print(f"ID: {emp_id}")
                print(f"Name: {details['name']}")
                print(f"Department: {details['department']}")
                print(f"Salary: ₹{details['salary']}")
                print("-" * 30)
        else:
            print("No Employee Records Found!")

    elif choice == "3":
        emp_id = input("Enter Employee ID to Search: ")

        if emp_id in employees:
            details = employees[emp_id]
            print(f"\nName: {details['name']}")
            print(f"Department: {details['department']}")
            print(f"Salary: ₹{details['salary']}")
        else:
            print("Employee Not Found!")

    elif choice == "4":
        emp_id = input("Enter Employee ID to Update: ")

        if emp_id in employees:
            employees[emp_id]["name"] = input("Enter New Name: ")
            employees[emp_id]["department"] = input("Enter New Department: ")
            employees[emp_id]["salary"] = float(input("Enter New Salary: "))

            print("Employee Updated Successfully!")
        else:
            print("Employee Not Found!")

    elif choice == "5":
        emp_id = input("Enter Employee ID to Delete: ")

        if emp_id in employees:
            del employees[emp_id]
            print("Employee Deleted Successfully!")
        else:
            print("Employee Not Found!")

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
