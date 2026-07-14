#staff scheduler prototype
employees = []

def add_employee():
    employee_name = input("Enter employee name: ")
    employees.append(employee_name)
    print("Employee added")

add_employee()

def view_employees():
    print("Current employees: ")
    
    for index, employee in enumerate(employees):
        print(f" {index + 1}. " + employee)

view_employees()
