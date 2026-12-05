import csv
import os


def load_csv_file(file_path):
    """Loads the list of students from a CSV file and converts numeric grades."""
    try:
        if not os.path.exists(file_path):
            print(f"\nFile '{file_path}' not found. Starting with an empty list.")
            return []

        students = []
        with open(file_path, mode="r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            # Read all rows into memory BEFORE the 'with' block closes the file
            for row in reader:
                students.append(
                    {
                        "name": row["name"],
                        "section": row["section"],
                        "spanish_note": float(row["spanish_note"]),
                        "english_note": float(row["english_note"]),
                        "social_note": float(row["social_note"]),
                        "sciences_note": float(row["sciences_note"]),
                    }
                )

        return students

    except FileNotFoundError:
        print(f"\nError: The file '{file_path}' was not found.")
        return []
    except KeyError as error:
        print(f"\nError: Missing expected column in CSV file: {error}")
        return None
    except ValueError:
        print("\nError: Corrupted grade data in CSV file. Grades must be numbers.")
        return None
    except OSError as error:
        print(f"\nError: Could not read file. Details: {error}")
        return None
    except Exception as error:
        print(f"\nAn unexpected error occurred while reading CSV: {error}")
        return None
