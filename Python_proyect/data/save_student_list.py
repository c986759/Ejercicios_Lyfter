import json
import os


def save_student_list(file_path, student_list):
    # Saves the updated list of students to the JSON file, creating folders if needed.
    try:
        if not isinstance(student_list, list):
            raise ValueError("Data to save must be a list.")

        # Automatically create the parent directory (e.g., 'files/') if it doesn't exist
        directory = os.path.dirname(file_path)
        if directory:
            os.makedirs(directory, exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as file_handle:
            json.dump(student_list, file_handle, indent=4)

        return True

    except (IOError, OSError) as error:
        print(f"File error while saving data: {error}")
        return False
    except ValueError as error:
        print(f"Validation error: {error}")
        return False
    except Exception as error:
        print(f"An unexpected error occurred while saving data: {error}")
        return False
