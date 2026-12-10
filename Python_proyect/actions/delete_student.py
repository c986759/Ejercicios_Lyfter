from actions.search_student import search_student


def delete_student(student_list):

    # Searches for a student using search_student, asks for confirmation,
    # and removes them from the list.
    # Returns the updated list if deleted, or None if not found or cancelled.

    try:
        if not student_list:
            print("The student list is empty. Nothing to delete.")
            return None

        # Call search_student (prompts for name & section and returns a list)
        existing_student = search_student(student_list)

        if not existing_student:
            print("Student was not found. Nothing to delete.")
            input("Press Enter to continue...")
            return None

        # Extract the validated name and section from the returned list
        target_name = existing_student[0]["name"]
        target_section = existing_student[0]["section"]

        # Step 2: Ask for confirmation before deleting
        while True:
            confirm = (
                input(
                    f"Are you sure you want to delete '{target_name}' from section '{target_section}'? (Y/N): "
                )
                .strip()
                .upper()
            )

            if confirm == "N":
                print("Deletion cancelled. No changes were made.")
                input("Press Enter to continue...")
                return None
            elif confirm == "Y":
                break
            else:
                print("Invalid input. Please enter 'Y' for Yes or 'N' for No.")

        # Step 3: Filter out the matching student
        updated_list = [
            student
            for student in student_list
            if not (
                student.get("name", "").lower() == target_name.lower()
                and student.get("section", "").lower() == target_section.lower()
            )
        ]

        print(
            f"Student '{target_name}' in section '{target_section}' was removed from the list."
        )

        return updated_list

    except KeyError as error:
        print(f"Data format error: Missing key {error} in student record.")
        return None
    except Exception as error:
        print(f"An unexpected error occurred while deleting the student: {error}")
        return None
