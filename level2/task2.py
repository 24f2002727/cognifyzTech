import random

print("Welcome to the Number Guesser Game!")

# Get the range from the user
try:
    min_range = int(input("Enter the minimum number for the range: "))
    max_range = int(input("Enter the maximum number for the range: "))
    
    if min_range >= max_range:
        print("Invalid range. Minimum must be less than maximum.")
        exit()
    
    # Generate a random number between min_range and max_range
    number = random.randint(min_range, max_range)
    
    print(f"I'm thinking of a number between {min_range} and {max_range}. Can you guess it?")
    
    attempts = 0
    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            
            if guess < min_range or guess > max_range:
                print(f"Please enter a number between {min_range} and {max_range}.")
                continue
            
            if guess < number:
                print("Too low! Try again.")
            elif guess > number:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You guessed the correct number {number} in {attempts} attempts.")
                break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            
except ValueError:
    print("Invalid input for range. Please enter valid numbers.")
