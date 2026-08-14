all_employees = []

#Add Employee
def add_employee(dictionary):
    if not isinstance(dictionary, dict):
        return """Error: wrong data type.\nPlease ensure employee info is entered as a dictionary"""

    required_keys = ["Name", "Age", "Role", "Availability"]
    missing_keys = []

    for key in required_keys:
        if key not in dictionary:
            missing_keys.append(key)

    if missing_keys:
        return "The following employee information is missing:\n" + "\n".join(missing_keys)

    dictionary["Name"] = dictionary["Name"].lower().strip()
    dictionary["Role"] = dictionary["Role"].lower().strip()
    dictionary["Availability"] = dictionary["Availability"].lower().strip()

    for employee in all_employees:
            if employee["Name"].lower().strip() == dictionary["Name"] and employee["Age"] == dictionary["Age"] and employee["Role"].lower().strip() == dictionary["Role"]:
                return f"Employee could not be added because employee {dictionary['Name']} already exists."
    
    all_employees.append(dictionary)
    employee_name = dictionary["Name"]
    return f"New employee {employee_name} added successfully!"

#View Employees
def view_employees(employee_list):
    if not isinstance(employee_list, list):
        return """Error: wrong data type.\nPlease ensure employee list is entered as a list."""
    
    all_current_employees = ""

    for employee in employee_list:
        all_current_employees += f"""Name: {employee["Name"].title()}\nAge: {employee["Age"]}\nRole: {employee["Role"]}\nAvailability: {employee["Availability"]}\n\n"""

    if all_current_employees == "":
        return "There are currently no employees on the system."

    return all_current_employees  

#Remove Employee
def remove_employee(employee_name, employee_list):
    if not isinstance(employee_list, list):
        return """Error: wrong data type.\nPlease ensure employee list is entered as a list."""

    if not isinstance(employee_name, str):
        return """Error: wrong data type.\nPlease ensure employee name is entered as a string."""
    
    employee_name = employee_name.lower().strip()

    matched_employees = []

    for employee in employee_list:
        if employee_name == employee["Name"]:
            matched_employees.append(employee)

    if len(matched_employees) >= 2:
        return matched_employees

    for index, employee in enumerate(employee_list):
        if employee_name == employee["Name"]:
            employee_list.pop(index)
            return f"Employee {employee_name} has been removed."
        
    return f"Employee {employee_name} could not be found."

#Update Employee
def update_employee(employee_list, index, key_to_update, new_value):
    if not isinstance(employee_list, list):
        return """Error: wrong data type.\nPlease ensure employee list is entered as a list."""

    if index > len(employee_list) - 1 or index < 0:
        return f"Employee at index position {index} could not be found."

    key_to_update = key_to_update.lower().strip().title()
    
    if isinstance(new_value, str):
        new_value = new_value.lower().strip()

    if key_to_update not in employee_list[index]:
        return f"""Error: invalid key\n{key_to_update} must be a key in {employee_list[index]}"""

    updated_employee_info = ""
    employee_list[index][key_to_update] = new_value
    updated_employee_info += f"""Name: {employee_list[index]["Name"]}\nAge: {employee_list[index]["Age"]}\nRole: {employee_list[index]["Role"]}\nAvailability: {employee_list[index]["Availability"]}\n\n"""

    return f"""Employee {employee_list[index]["Name"]} updated successfully.\n\n{updated_employee_info}"""

#Search Employees
def search_employees(employee_list, employee_name):

    if not isinstance(employee_list, list):
        return """Error: wrong data type.\nPlease ensure employee list is entered as a list."""
    if not isinstance(employee_name, str):
        return """Error: wrong data type.\nPlease ensure employee name is entered as a string."""

    employee_name = employee_name.lower().strip()

    matched_employees = []

    for employee in employee_list:
       if employee.get("Name") == employee_name:
          matched_employees.append(employee)

    if len(matched_employees) <= 0:
        return f"There are no employees called {employee_name}."

    search_results = ""

    for employee in matched_employees:
        search_results += f"""Name: {employee['Name']}\nAge: {employee['Age']}\nRole: {employee['Role']}\nAvailability: {employee['Availability']}\n\n"""

    return search_results
