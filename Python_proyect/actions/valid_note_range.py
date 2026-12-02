# Prompt the user for an integer within a given range.
def define_int_in_range(note_data, min_value, max_value):
    while True:
        try:
            note_value = input(note_data).strip()
            if note_value == "":
                raise ValueError("Input cannot be empty.")
            number = int(note_value)
            if number < 0:
                raise ValueError("Number cannot be negative.")
            if number < min_value or number > max_value:
                raise ValueError(f"Number must be between {min_value} and {max_value}.")
            return number
        except ValueError as error:
            print("Invalid input:", error)
