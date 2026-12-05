import csv
import os


def save_student_list(file_path, student_list):
    """Saves the updated list of students to a CSV file, creating folders if needed."""
    try:
        if not isinstance(student_list, list):
            raise ValueError("Data to save must be a list.")

        # Automatically create the parent directory (e.g., 'files/') if it doesn't exist
        directory = os.path.dirname(file_path)
        if directory:
            os.makedirs(directory, exist_ok=True)

        # Define the exact column headers matching the dictionary keys
        fieldnames = [
            "name",
            "section",
            "spanish_note",
            "english_note",
            "social_note",
            "sciences_note",
        ]

        # Open with newline="" to prevent extra blank rows on Windows
        with open(file_path, mode="w", encoding="utf-8", newline="") as file_handle:
            writer = csv.DictWriter(file_handle, fieldnames=fieldnames)

            # Write the header row first, then all student dictionaries
            writer.writeheader()
            writer.writerows(student_list)

        return True

    except (IOError, OSError) as error:
        print(f"File error while saving CSV data: {error}")
        return False
    except ValueError as error:
        print(f"Validation error: {error}")
        return False
    except Exception as error:
        print(f"An unexpected error occurred while saving CSV data: {error}")
        return False
