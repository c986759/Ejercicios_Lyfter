# Validate that the section follows the format: number + letter (e.g., 7A, 11B)
# Validate that the section is between 7A and 11Z (grades 7 to 11, letters A to Z)
def get_valid_section(message):
    while True:
        try:
            section = input(message).strip().upper()

            # Must be 2 or 3 characters long (e.g., 7A or 11B)
            if len(section) < 2 or len(section) > 3:
                raise ValueError("Section must be 2 or 3 characters (e.g., 7A, 11B).")

            grade_part = section[:-1]  # Everything except the last character
            group_letter = section[-1]  # Only the last character

            # Check if grade is a number between 7 and 11
            if not grade_part.isdigit() or not (7 <= int(grade_part) <= 11):
                raise ValueError("Grade must be between 7 and 11.")

            # Check if the last character is an English letter (A-Z)
            if not ("A" <= group_letter <= "Z"):
                raise ValueError("Group must be a letter from A to Z.")

            return section
        except ValueError as error:
            print("Invalid input:", error)
