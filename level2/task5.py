import re
from collections import Counter

def count_words_in_file(filename):
    """
    Reads a text file and counts the occurrences of each word.
    
    Args:
    filename (str): The path to the text file.
    
    Returns:
    dict: A dictionary with words as keys and counts as values.
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            text = file.read().lower()
            words = re.findall(r'\b\w+\b', text)
            return Counter(words)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return {}
    except Exception as e:
        print(f"Error reading file: {e}")
        return {}

# Main program
if __name__ == "__main__":
    filename = input("Enter the path to the text file: ")
    word_counts = count_words_in_file(filename)
    
    if word_counts:
        print("\nWord counts (in alphabetical order):")
        for word in sorted(word_counts):
            print(f"{word}: {word_counts[word]}")
    else:
        print("No words to count or error occurred.")
