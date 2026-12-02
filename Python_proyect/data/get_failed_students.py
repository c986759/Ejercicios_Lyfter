from data.get_averages import calculate_all_averages


def get_failed_students(student_list, passing_grade=70):

    # Filters and returns students whose overall average grade is strictly less than passing_grade (70).

    try:
        if not student_list:
            return []

        # Reuse calculate_all_averages to get name, section, and average
        all_averages = calculate_all_averages(student_list)
        if not all_averages:
            return []

        # Filter students with an average strictly below 70
        failed_list = [
            student for student in all_averages if student["average"] < passing_grade
        ]

        return failed_list

    except KeyError as error:
        print(f"Missing expected key in student average data: {error}")
        return []
    except Exception as error:
        print(f"An unexpected error occurred while filtering failed students: {error}")
        return []
