def fibonacci(n):
    """
    Generates the Fibonacci sequence up to n terms.
    
    Args:
    n (int): The number of terms to generate.
    
    Returns:
    list: A list containing the Fibonacci sequence up to n terms.
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        seq = [0, 1]
        for _ in range(2, n):
            seq.append(seq[-1] + seq[-2])
        return seq

# Main program
if __name__ == "__main__":
    try:
        n = int(input("Enter the number of terms for the Fibonacci sequence: "))
        if n < 0:
            print("Please enter a non-negative integer.")
        else:
            seq = fibonacci(n)
            print(f"Fibonacci sequence up to {n} terms: {seq}")
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
