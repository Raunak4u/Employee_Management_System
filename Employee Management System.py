# Employee Management System

# Step 1 - Sample Data
employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
}

# Step 2 - Add Employee
def add_employee():
    emp_id = int(input("Enter Employee ID: "))

    if emp_id in employees:
        print("Employee ID already exists. Try new ID.")
        return

    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    department = input("Enter Department: ")
    salary = int(input("Enter Salary: "))

    employees[emp_id] = {
        'name': name,
        'age': age,
        'department': department,
        'salary': salary
    }

    print("Employee added successfully!\n")
    
# Step 3 - View Employees
def view_employees():
    if not employees:
        print("No employees available.\n")
        return

    print("\nID\tName\tAge\tDepartment\tSalary")
    print("-------------------------------------------")
    for emp_id, details in employees.items():
        print(emp_id, "\t", details['name'], "\t", details['age'], "\t", details['department'], "\t\t", details['salary'])
    print()
    
# Step 4 - Search Employee
def search_employee():
    emp_id = int(input("Enter Employee ID to search: "))

    if emp_id in employees:
        emp = employees[emp_id]
        print("\nEmployee Found")
        print("Name:", emp['name'])
        print("Age:", emp['age'])
        print("Department:", emp['department'])
        print("Salary:", emp['salary'])
        print()
    else:
        print("Employee not found.\n")
        
# Step 5  - Menu System
def main_menu():
    while True:
        print("===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            print("Thank you for using EMS")
            break
        else:
            print("Invalid choice. Try again.\n")

# Run Program
main_menu()