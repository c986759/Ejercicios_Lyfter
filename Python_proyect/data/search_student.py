from actions.nom_empty_or_number import get_non_empty_text
from actions.get_valid_section import get_valid_section


def search_student(student_list, name=None, section=None):

    # Searches for a specific student by name and section.
    # If name and section are not provided, prompts the user for input.
    # Returns a list with the matching student.

    try:
        if not student_list:
            return []

        # Prompt user only if name and section were not passed as arguments
        if name is None or section is None:
            print("Enter student details to search")
            print(" -------------------------------")
            name = get_non_empty_text(
                "Student's name (numbers are not allowed; only letters): "
            )
            section = get_valid_section("Enter section (e.g., 7A, 11B): ")

        # Filter matching student (case-insensitive for better UX)
        result = [
            student
            for student in student_list
            if student.get("name", "").lower() == name.lower()
            and student.get("section", "").lower() == section.lower()
        ]
        return result

    except Exception as error:
        print(f"Error searching for student: {error}")
        return []
