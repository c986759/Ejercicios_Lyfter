from menu.options_menu import menu_items
from data.load_json_file import load_json_file
from data.create_new_student import create_student_record
from data.print_student_report import print_student_report
from data.search_student import search_student
from data.save_student_list import save_student_list
from data.get_averages import get_top_three_averages, calculate_all_averages
from data.delete_student import delete_student
from data.get_failed_students import get_failed_students
from actions.clear_screen import clear_console


# Main block
def main():
    file_path = "files/students.json"

    # The while True loop keeps the student system running indefinitely.
    while True:
        try:
            # Clear the screen at the start of every menu cycle
            clear_console()

            # 1. Ask for the menu option first
            menu_option_selected = menu_items()

            # Exit option first (no need to load the JSON file)
            if menu_option_selected == 8:
                print("Thank you for using the student system. Goodbye!")
                break

            # 2. Load data once per iteration
            student_list = load_json_file(file_path)

            # If JSON is corrupted (returns None), skip operations to prevent data loss
            if student_list is None:
                print("Cannot proceed due to a corrupted JSON file.")
                input("Press Enter to continue...")
                continue

            # 3. Option 2 (Add) works even if student_list is empty [] (new file)
            if menu_option_selected == 2:
                new_student = create_student_record(student_list)
                if new_student:
                    student_list.append(new_student)
                    if save_student_list(file_path, student_list):
                        print("Student added and saved successfully.")
                        input("Press Enter to continue...")
                continue

            # 4. All other options (1, 3, 4, 5, 6, 7) require existing student records
            if not student_list:
                print("No student records available. Please add a student first.")
                input("Press Enter to continue...")
                continue

            # Search and print a single student
            if menu_option_selected == 1:
                found_student = search_student(student_list)
                print_student_report(found_student, report_type="single_student")

            # Delete a student
            elif menu_option_selected == 3:
                updated_students = delete_student(student_list)
                if updated_students is not None:
                    save_student_list(file_path, updated_students)

            # Display the list of all existing students
            elif menu_option_selected == 4:
                print_student_report(student_list, report_type="all_grades")

            # Display top 3 averages
            elif menu_option_selected == 5:
                top_3 = get_top_three_averages(student_list)
                print_student_report(top_3, report_type="top_3")

            # Calculate and print all averages
            elif menu_option_selected == 6:
                all_avgs = calculate_all_averages(student_list)
                print_student_report(all_avgs, report_type="all_averages")

            # Display failed students (average < 70)
            elif menu_option_selected == 7:
                failed_students = get_failed_students(student_list, passing_grade=70)
                if failed_students:
                    print_student_report(failed_students, report_type="failed_students")
                else:
                    print("Great news! No students have a failing average.")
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


if __name__ == "__main__":
    main()
