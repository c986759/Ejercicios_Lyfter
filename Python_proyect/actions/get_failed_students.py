from actions.get_averages import calculate_all_averages


def get_failed_students(student_list, passing_grade=60):
    """
    Filters and returns students who have at least one subject grade
    strictly less than passing_grade (60).
    """
    try:
        if not student_list:
            return []

        grade_keys = ("spanish_note", "english_note", "social_note", "sciences_note")

        # Include the student if ANY of their subject grades is below 60
        failed_list = [
            student
            for student in student_list
            if any(float(student[key]) < passing_grade for key in grade_keys)
        ]

        return failed_list

    except KeyError as error:
        print(f"Missing expected grade key in student record: {error}")
        return []
    except ValueError:
        print("Invalid grade value. Grades must be numeric.")
        return []
    except Exception as error:
        print(f"An unexpected error occurred while filtering failed students: {error}")
        return []
