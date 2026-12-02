# Prompt the user for a non-empty string.
def get_non_empty_text(message):
    while True:
        try:
            text = input(message).strip()
            if text == "":
                raise ValueError("Input cannot be empty.")
            if not text.replace(" ", "").isalpha():
                raise ValueError("Input must contain only letters.")
            return text
        except ValueError as error:
            print("Invalid input:", error)
