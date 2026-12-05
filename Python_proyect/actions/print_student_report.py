def print_student_report(data, report_type="all_grades"):

    # this funtion Prints different student reports based on the report_type parameter.
    # Supports both a list of dictionaries (e.g., from csv.DictReader) and a single dictionary.
    # Valid types: 'all_grades', 'single_student', 'all_averages', 'top_3', 'failed_students'

    try:
        if data is None:
            print("No data available to print due to a previous error.")
            return

        # If a single dictionary is passed directly, wrap it in a list to keep iteration uniform
        if isinstance(data, dict):
            data = [data]
        else:
            # Convert iterator/DictReader to a list in case it wasn't converted yet
            data = list(data)

        if not data:
            print("The requested data was not found in the list of existing students.")
            input("Press Enter to continue...")
            return

        print("\n" + "=" * 60)

        # Format 1: Full list, Single student, or Failed students (Same columns)
        if report_type in ["all_grades", "single_student", "failed_students"]:
            if report_type == "all_grades":
                title = "ALL STUDENTS GRADES"
            elif report_type == "single_student":
                title = "STUDENT SEARCH RESULT"
            else:
                title = "FAILED STUDENTS (AT LEAST ONE GRADE < 60)"

            print(f"{title:^60}")
            print("=" * 60)
            print(
                f"{'Name':<12} {'Section':<9} {'Spanish':<9} {'English':<9} {'Social':<9} {'Sciences':<9}"
            )
            print("-" * 60)

            for est in data:
                print(
                    f"{est['name']:<12} {est['section']:<9} "
                    f"{est['spanish_note']:<9} {est['english_note']:<9} "
                    f"{est['social_note']:<9} {est['sciences_note']:<9}"
                )

        # Format 2: All students averages OR Failed students averages (Same columns)
        elif report_type in ["all_averages", "failed_students"]:
            title = (
                "ALL STUDENTS AVERAGES"
                if report_type == "all_averages"
                else "FAILED STUDENTS (AVERAGE < 70)"
            )
            print(f"{title:^60}")
            print("=" * 60)
            print(f"{'Name':<20} {'Section':<15} {'Average':<15}")
            print("-" * 60)

            for est in data:
                # Cast to float in case CSV reader stored values as strings
                avg_val = float(est["average"])
                print(f"{est['name']:<20} {est['section']:<15} {avg_val:<15.2f}")

        # Format 3: Top 3 averages (Includes Rank column)
        elif report_type == "top_3":
            print(f"{'TOP 3 STUDENT AVERAGES':^60}")
            print("=" * 60)
            print(f"{'Rank':<8} {'Name':<20} {'Section':<15} {'Average':<15}")
            print("-" * 60)

            for index, est in enumerate(data, start=1):
                # Cast to float in case CSV reader stored values as strings
                avg_val = float(est["average"])
                print(
                    f"#{index:<7} {est['name']:<20} {est['section']:<15} {avg_val:<15.2f}"
                )

        else:
            raise ValueError(f"Unknown report type: '{report_type}'")

        print("=" * 60)
        input("Press Enter to continue...")

    except KeyError as error:
        print(f"Formatting error: Missing key {error} in the provided data.")
    except ValueError as error:
        print(f"Report Error: {error}")
    except Exception as error:
        print(f"An unexpected error occurred while printing the report: {error}")
