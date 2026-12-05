import json
import os
from actions.save_student_list import save_student_list


def load_json_file(file_path):
    # Loads the list of students from a JSON file. Creates it if it doesn't exist.
    try:
        # Check if the file exists first
        if not os.path.exists(file_path):
            print("File not found. Creating a new empty student database...")
            save_student_list(file_path, [])
            return []

        with open(file_path, "r", encoding="utf-8") as file_handle:
            data = json.load(file_handle)

        if not isinstance(data, list):
            raise ValueError("JSON root must be a list.")

        return data

    except json.JSONDecodeError:
        print("JSON file is corrupted. Aborting to prevent data loss.")
        return None
    except ValueError as error:
        print(f"Invalid JSON structure: {error}")
        print("Aborting to prevent data loss.")
        return None
    except Exception as error:
        print(f"An unexpected error occurred while loading data: {error}")
        return None
