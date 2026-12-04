"""
MAIN MODULE - EQUIPMENT CHECKLIST SYSTEM
This script manages the command-line user interface (CLI) for the inspection system.
It handles inspector authentication, checklist entry and inspection reports.
"""
import database
import operations

valid_equipment = ["RTG-01", "RTG-02", "RTG-03", "RTG-04", "RTG-05", "RTG-06", "RTG-07", "RTG-08", "RS-01", "RS-02", "RS-03", "RS-04"]

def pause():
    """
    Pauses the terminal screen.
    Waits for user input before moving on to the next screen.
    """
    input("\nPress ENTER to continue...")

def display_menu():
    """
    Displays the main options menu in the terminal.
    Shows the commands available to the user.
    """
    print("=" * 50)
    print(" EQUIPMENT CHECKLIST")
    print("=" * 50)
    print("1. Register new inspection")
    print("2. List inspections")
    print("0. Exit")
    print("=" * 50)

def login_screen():
    """
    Manages the login screen for the maintenance inspector.

    Allows up to 3 login attempts. If the credentials match a registered inspector, returns that inspector's data; otherwise, access is blocked.
    Returns:
        dict: The inspector's data if login succeeds.
        None: If access is denied after 3 failed attempts.
    """
    attempts = 0

    while attempts < 3:
        print("\n--- LOGIN ---")
        name = input("Name: ").strip()
        registration_id = input("Registration number: ").strip()

        inspector = operations.login(name, registration_id)

        if inspector:
            print(f"\nWelcome, {name}!")
            return inspector
        else:
            attempts += 1
            print(f"\nIncorrect name or registration number. Attempt {attempts} of 3.")

    print("\nAccess denied. Too many failed attempts.")
    return None

def register_inspection_screen(logged_inspector): 
    """
    Manages the flow for filling in and saving a new technical inspection.
    
    Goes through each item configured in the operations checklist, asks for its status (OK/Issue) and requires a note whenever a problem is reported.
    
    Parameters:
    logged_inspector (dict): Data of the inspector performing the inspection
    """  
    print("\n--- REGISTER NEW INSPECTION ---")

    machine_type = input("Machine type (RTG / RS): ").strip()

    equipment_number = input("Equipment number (e.g. RTG-05): ").strip()
    
    while equipment_number not in valid_equipment:
        print("Invalid equipment! Please enter a valid number.")
        equipment_number = input("Equipment number (e.g. RTG-05): ").strip()

    print("\nNow let's go through each checklist item.")

    for item in operations.checklist_items:
        print(f"\nItem: {item['item_name']}")
        response = input("Status (OK / Issue): ").strip()
        item["status"] = response

        if response == "Issue":
            item["observation"] = input("Notes: ").strip()
        else:
            item["observation"] = ""

    final_result = input("\nFinal result (Released / Blocked): ").strip()

    inspection_id = operations.register_inspection(
        machine_type,
        equipment_number,
        logged_inspector["name"],
        final_result,
        operations.checklist_items
    )

    print(f"\nInspection registered successfully! (ID {inspection_id})")

def list_inspections_screen():
    """
    Manages the inspection report and lookup screen.
    Asks for an optional equipment filter. If left blank, the full history of all inspections is shown.
    """
    print("\n--- LIST INSPECTIONS ---")
    equipment_number = input("Filter by equipment (leave blank to list all): ").strip()

    equipment_number = equipment_number if equipment_number else None

    results = operations.list_inspections(equipment_number)

    if not results:
        print("\nNo inspections found.")
        return
    
    print(f"\n{len(results)} inspection(s) found:")
    for inspection in results:
        print("-" * 50)
        print(f"ID: {inspection['id']}")
        print(f"Machine: {inspection['machine_type']} - {inspection['equipment_number']}")
        print(f"Inspector: {inspection['maintenance_inspector']}")
        print(f"Date: {inspection['datetime']}")
        print(f"Result: {inspection['final_result']}")
        print("-" * 50)

def main():
    # 1. Make sure the tables exist
    database.create_inspections_table()
    database.create_inspection_items_table()
    database.create_inspectors_table()

    # 2. Log in
    logged_inspector = login_screen()

    # 3. If login failed, exit the program here
    if logged_inspector is None:
        return

    # 4. Menu loop
    while True:
        display_menu()
        option = input("Choose an option: ").strip()

        if option == "1":
            register_inspection_screen(logged_inspector)
        elif option == "2":
            list_inspections_screen()
        elif option == "0":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid option.")

        pause()

if __name__ == "__main__":
    main()