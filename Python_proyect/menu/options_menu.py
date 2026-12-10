def menu_items():
    # available menu options()
    current_option = 0
    options_menu_student = [
        "Load student list from CSV file",
        "Search for a student",
        "Enter new student data",
        "Delete student",
        "View all existing students",
        "Top 3 students with the best average grade",
        "View the average grade for all students",
        "View students who failed",
        "Export current information to a CSV file",
        "Exit",
    ]

    print("\nWelcome to the Student System")
    print("Please select the desired menu option.: ")
    for i, item_menu in enumerate(options_menu_student):
        print(f"{i+1}. {item_menu}")
    print("-" * 45)

    # We create a loop that continues until the user enters a valid option.
    while True:
        try:
            option_selected = int(
                input(
                    f"Valid system options, only from (1-{len(options_menu_student)}): "
                )
            )

            # Explicitly validate the range to prevent 0 or negative numbers from indexing the list
            if 1 <= option_selected <= len(options_menu_student):

                print("----------------------------------------")
                print("----------------------------------------")
                print(f"Selected option: {option_selected}")
                print(f"Menu item: {options_menu_student[option_selected - 1]}")

                # We return the valid option selected by the user.
                return option_selected
            else:
                print(
                    f"Error: Please enter only an integer between 1 and {len(options_menu_student)}."
                )
                print("-" * 30)  # dividing line
                input("Press Enter to continue...")

        except ValueError:
            print(
                f"Error: Please enter only an integer between 1 and {len(options_menu_student)}."
            )
            print("-" * 30)  # dividing line
            input("Press Enter to continue...")
