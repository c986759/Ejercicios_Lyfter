import os
from menu.options_menu import menu_items
from actions.clear_screen import clear_console
from data.save_student_list import save_student_list
from data.load_csv_file import load_csv_file
from actions.search_student import search_student
from actions.print_student_report import print_student_report
from actions.get_failed_students import get_failed_students
from actions.create_new_student import create_student_record
from actions.delete_student import delete_student
from actions.get_averages import (
    get_top_three_averages,
    calculate_all_averages,
    calculate_all_class_averages,
)


def endless_cycle():
    # file_csv_path = "files/students.json"
    file_csv_path = "files/students.csv"
    # 2. Initialize empty in-memory list so the user can start working immediately.
    student_list = []

    # Track whether the user imported a CSV or made unexported changes in memory
    is_csv_loaded = False
    has_unsaved_changes = False

    # The while True loop keeps the student system running indefinitely.
    while True:
        try:
            # Clear the screen at the start of every menu cycle
            clear_console()

            # 1. Ask for the menu option first
            menu_option_selected = menu_items()

            # Option 10: Exit (Check for unsaved changes first)
            if menu_option_selected == 10:
                if has_unsaved_changes:
                    while True:
                        choice = (
                            input(
                                "\nYou have unsaved changes in memory. Do you want to export to CSV before exiting? (Y/N): "
                            )
                            .strip()
                            .upper()
                        )

                        if choice == "Y":
                            if save_student_list(file_csv_path, student_list):
                                print("Changes exported successfully.")
                            else:
                                print("Error exporting changes to CSV.")
                            break
                        elif choice == "N":
                            print("Exiting without saving recent changes.")
                            break
                        else:
                            print("Invalid input. Please enter 'Y' or 'N'.")

                print("Thank you for using the student system. Goodbye!")
                break

            # Option 1: Manually import student records from the CSV file
            if menu_option_selected == 1:
                if student_list or has_unsaved_changes:
                    confirm = (
                        input(
                            "\nWarning: You currently have data in memory. Importing the CSV will discard your current in-memory list. Continue? (Y/N): "
                        )
                        .strip()
                        .upper()
                    )
                    if confirm != "Y":
                        print("Import cancelled. Keeping your in-memory list.")
                        input("Press Enter to continue...")
                        continue

                loaded_data = load_csv_file(file_csv_path)
                if loaded_data is not None:
                    student_list = loaded_data
                    is_csv_loaded = True
                    has_unsaved_changes = False
                    if student_list:
                        print(
                            f"CSV imported successfully. {len(student_list)} student(s) loaded into memory."
                        )
                else:
                    print("Failed to import CSV file.")
                input("Press Enter to continue...")
                continue

            # If CSV is corrupted (returns None), skip operations to prevent data loss
            if student_list is None:
                print("Cannot proceed due to a corrupted CSV file.")
                input("Press Enter to continue...")
                continue

            # 3. Option 3 (Add) works directly on the in-memory list even if no CSV was loaded
            if menu_option_selected == 3:
                new_student = create_student_record(student_list)
                if new_student:
                    student_list.append(new_student)
                    has_unsaved_changes = True
                    print(
                        "Student added to memory. Remember to export (Option 9) to save to CSV."
                    )
                    input("Press Enter to continue...")

                continue

            # 4. All other options (2, 4, 5, 6, 7, 8, 9) require at least one student in memory
            if not student_list:
                print(
                    "No student records in memory. Please import a CSV (Option 1) or add a student first (Option 3)."
                )
                input("Press Enter to continue...")
                continue

            # Search and print a single student
            if menu_option_selected == 2:
                found_student = search_student(student_list)
                print_student_report(found_student, report_type="single_student")

            # Delete a student
            elif menu_option_selected == 4:
                updated_students = delete_student(student_list)
                if updated_students is not None:
                    student_list = updated_students
                    has_unsaved_changes = True
                    print("Remember to export (Option 9) to save this deletion to CSV.")
                    input("Press Enter to continue...")

            # Display the list of all existing students
            elif menu_option_selected == 5:
                print_student_report(student_list, report_type="all_grades")

            # Display top 3 averages
            elif menu_option_selected == 6:
                top_3 = get_top_three_averages(student_list)
                print_student_report(top_3, report_type="top_3")

            # Calculate and print all averages
            elif menu_option_selected == 7:
                all_avgs = calculate_all_averages(student_list)
                all_class_avg = calculate_all_class_averages(student_list)
                print(
                    f"The overall average for the entire class is: {round(all_class_avg, 2)}, total students: {len(student_list)}"
                )
                print_student_report(all_avgs, report_type="all_averages")

            # Display failed students (at least one grade < 60)
            elif menu_option_selected == 8:
                failed_students = get_failed_students(student_list, passing_grade=60)
                if failed_students:
                    print_student_report(failed_students, report_type="failed_students")
                else:
                    print("Great news! No students have failed any subject.")
                    input("Press Enter to continue...")

            # Save to CSV files (Option 9)
            elif menu_option_selected == 9:
                # Warn if a CSV file already exists on disk (especially if user started in memory without importing it)
                if os.path.exists(file_csv_path) and not is_csv_loaded:
                    confirm_overwrite = (
                        input(
                            f"\nWarning: '{file_csv_path}' already exists on disk and was not imported. Exporting will overwrite it with your current in-memory list. Continue? (Y/N): "
                        )
                        .strip()
                        .upper()
                    )
                    if confirm_overwrite != "Y":
                        print("Export cancelled.")
                        input("Press Enter to continue...")
                        continue

                if save_student_list(file_csv_path, student_list):
                    has_unsaved_changes = False
                    is_csv_loaded = True
                    print("Student CSV file exported successfully.")
                    input("Press Enter to continue...")
                else:
                    print("Error updating the file.")
                    input("Press Enter to continue...")

            else:
                print("Invalid option. Please try again.")
                input("Press Enter to continue...")

        except KeyboardInterrupt:
            # Handles Ctrl+C gracefully
            print("\nProgram interrupted by user. Exiting...")
            break
        except Exception as error:
            # Catches any unexpected runtime error so the menu doesn't crash
            print(f"An unexpected error occurred in the main menu: {error}")
            input("Press Enter to continue...")
