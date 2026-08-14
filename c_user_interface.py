import b_employee_functions as ef

def user_interface():
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Remove Employee")
    print("4. Update Employee")
    print("5. Search Employees")
    print("6. Exit")

def run():

    ui_loop_control = True

    while ui_loop_control:
        user_interface()
        user_choice = input("""\nWhat would you like to do?\nPlease enter a number: """).strip()

        if user_choice == "1":
            employee_name = input("Enter new employee's first and last name: ")
            employee_age = input("Enter their age: ")
            while not employee_age.isnumeric():
                print("Error: age must be entered as a number")
                employee_age = input("Enter their age: ")
            employee_role = input("Enter their role: ")
            employee_availability = input("Enter their availability: ")

            new_employee_dictionary = dict(Name = employee_name, Age = employee_age, Role = employee_role, Availability = employee_availability)

            print(ef.add_employee(new_employee_dictionary))

        elif user_choice == "2":
            print(ef.view_employees(ef.all_employees))

        elif user_choice == "3":
            employee_to_remove = input("Which employee do you want to remove? ")
            result = ef.remove_employee(employee_to_remove, ef.all_employees)

            if isinstance(result, str):
                print(result)
                
            else:
                print(f"There are multiple employees called {employee_to_remove}:\n\n")
                for employee in result:
                    print(f"""Name: {employee["Name"].title()}\nAge: {employee["Age"]}\nRole: {employee["Role"]}\nAvailability: {employee["Availability"]}\n\n""")
                removal_choice = input(f"Choose which employee to remove by entering a number between 1 and {len(result)}: ")

                while not removal_choice.isnumeric() or int(removal_choice) > len(result) or int(removal_choice) <= 0:
                    print("Error: invalid choice")
                    removal_choice = input(f"Choose which employee to remove by entering a number between 1 and {len(result)}: ")

                removal_choice = int(removal_choice) - 1
                ef.all_employees.remove(result[removal_choice])
                print(f"Employee {result[removal_choice]['Name']} has been removed.")

        elif user_choice == "4":
            employee_to_update = input("Please enter the name of the employee you would like to update: ").lower().strip()

            matched_employees = []
            for employee in ef.all_employees:
                if employee_to_update == employee["Name"]:
                    matched_employees.append(employee)
            if len(matched_employees) >= 2:
                print(f"There are multiple employees called {employee_to_update}:\n\n")
                for employee in matched_employees:
                    print(f"""Name: {employee["Name"].title()}\nAge: {employee["Age"]}\nRole: {employee["Role"]}\nAvailability: {employee["Availability"]}\n\n""")

                update_choice = input(f"Choose which employee you want to update by entering a number between 1 and {len(matched_employees)}: ")

                while not update_choice.isnumeric() or int(update_choice) > len(matched_employees) or int(update_choice) <= 0:
                    print("Error: invalid choice")
                    update_choice = input(f"Choose which employee you want to update by entering a number between 1 and {len(matched_employees)}: ")

                update_choice = int(update_choice)
                update_choice = update_choice - 1

                employee_to_update = matched_employees[update_choice]

            elif len(matched_employees) <= 0:
                print(f"Error: {employee_to_update} does not exist")
                continue
            
            else:
                for employee in ef.all_employees:
                    if employee.get("Name") == employee_to_update:
                        employee_to_update = employee

            index = ef.all_employees.index(employee_to_update)

            key_to_update = input(f"Do you want to update {employee_to_update['Name']}'s name, age, role or availability? Please type your answer: ").lower().strip().title()
            while key_to_update not in employee_to_update:
                print("Error: invalid choice")
                key_to_update = input(f"Do you want to update {employee_to_update['Name']}'s name, age, role or availability? Please type your answer: ").lower().strip().title()

            new_value = input(f"What should {employee_to_update['Name']}'s new {key_to_update} be? ")

            print(ef.update_employee(ef.all_employees, index, key_to_update, new_value))

        elif user_choice == "5":
            employee_name = input("Enter the name of an employee: ").strip()

            while employee_name.isnumeric():
                print("Error: employee name cannot be a number")
                employee_name = input("Enter the name of an employee: ").strip()

            print(ef.search_employees(ef.all_employees, employee_name))

        elif user_choice == "6":
            ui_loop_control = False
            print("Goodbye.")

        else:
            print(f"""Error: option {user_choice} does not exist.\nPlease choose one of the following options""")

if __name__ == "__main__":
    run()