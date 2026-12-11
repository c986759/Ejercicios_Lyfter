def calculate_all_averages(student_list):
    # Calculates the average grade for each student in the list.
    try:
        if not student_list:
            return []

        averages_list = []
        for student in student_list:
            # Extract grades and calculate average
            total = (
                student["spanish_note"]
                + student["english_note"]
                + student["social_note"]
                + student["sciences_note"]
            )
            avg = total / 4

            averages_list.append(
                {
                    "name": student["name"],
                    "section": student["section"],
                    "average": round(avg, 2),
                }
            )

        return averages_list

    except KeyError as error:
        print(f"Missing expected grade key in student record: {error}")
        return []
    except TypeError:
        print("Invalid grade data type. Grades must be numbers.")
        return []
    except Exception as error:
        print(f"Error calculating averages: {error}")
        return []


def get_top_three_averages(student_list):
    """Returns the top 3 students with the highest average grades."""
    try:
        all_averages = calculate_all_averages(student_list)
        if not all_averages:
            return []

        # Sort descending by 'average' and slice the first 3
        sorted_students = sorted(all_averages, key=lambda x: x["average"], reverse=True)
        return sorted_students[:3]

    except Exception as error:
        print(f"Error getting top three averages: {error}")
        return []


def calculate_all_class_averages(student_list):
    """Returns the top 3 students with the highest average grades."""
    try:
        all_averages = calculate_all_averages(student_list)

        if not student_list:
            return []

        # Sum all student averages and divide by the total number of students
        total_sum = sum(student["average"] for student in all_averages)
        class_average = total_sum / len(all_averages)
        return class_average

    except Exception as error:
        print(f"Error getting all class avg: {error}")
        return []
