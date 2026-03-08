def is_palindrome(text):
    """
    Checks whether a given string is a palindrome.
    A palindrome reads the same backward as forward.

    Args:
        text (str): The string to check

    Returns:
        bool: True if the string is a palindrome, False otherwise
    """
    # Convert to lowercase for case-insensitive comparison
    text = text.lower()

    # Remove spaces and non-alphanumeric characters
    cleaned_text = ''.join(char for char in text if char.isalnum())

    # Check if cleaned text equals its reverse
    return cleaned_text == cleaned_text[::-1]


def is_palindrome_simple(text):
    """
    Checks if a simple string is a palindrome (case-insensitive).
    Does not remove spaces or punctuation.

    Args:
        text (str): The string to check

    Returns:
        bool: True if the string is a palindrome, False otherwise
    """
    # Convert to lowercase
    text = text.lower()

    # Check if text equals its reverse
    return text == text[::-1]


# Example usage
if __name__ == "__main__":
    print("Palindrome Checker")
    print("-" * 50)

    # Get input from user
    user_input = input("Enter a word or phrase to check: ")

    if is_palindrome(user_input):
        print(f"'{user_input}' is a palindrome!")
    else:
        print(f"'{user_input}' is not a palindrome.")


