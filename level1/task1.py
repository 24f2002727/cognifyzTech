def reverse_string(s):
    """
    Reverses a string.

    Args:
        s (str): The input string to reverse

    Returns:
        str: The reversed string
    """
    return s[::-1]


# Example usage
if __name__ == "__main__":
    strInput=input()
    print(reverse_string(strInput))
