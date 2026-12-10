from actions.nom_empty_or_number import get_non_empty_text
from actions.valid_note_range import define_int_in_range
from actions.get_valid_section import get_valid_section
from actions.search_student import search_student


# Collect a single new Student dictionary from user input.
def create_student_record(student_list):
    # Creates and returns a new student dictionary if it does not already exist.
    try:
        if student_list is None:
            print("Invalid student list.")
            return None

        student = {}
        print("Enter the details for the new Student")
        print(" -------------------------------")
        student["name"] = get_non_empty_text(
            "Student's name (numbers are not allowed; only letters): "
        )
        student["section"] = get_valid_section("Enter section (e.g., 7A, 11B): ")

        # We check whether the student does not exist in the JSON.
        existing_student = search_student(
            student_list, student["name"], student["section"]
        )

        if existing_student:
            print(
                f"Student '{student['name']}' in section '{student['section']}' already exists."
            )
            input("Press Enter to continue...")
            return None

        student["spanish_note"] = define_int_in_range(
            "Enter the grade for the following course: Spanish (0 to 100): ", 0, 100
        )
        student["english_note"] = define_int_in_range(
            "Enter the grade for the following course: English (0 to 100): ", 0, 100
        )
        student["social_note"] = define_int_in_range(
            "Enter the grade for the following course: Social Studies (0 to 100): ",
            0,
            100,
        )
        student["sciences_note"] = define_int_in_range(
            "Enter the grade for the following course: Sciences (0 to 100): ", 0, 100
        )
        print(f"The new student {student['name']} was created successfully")
        return student

    except KeyError as error:
        print(f"Data format error: Missing key {error} in student record.")
        return None
    except Exception as error:
        print(f"An unexpected error occurred while creating the student: {error}")
        return None
