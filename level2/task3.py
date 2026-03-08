import re

def check_password_strength(password):
    """
    Evaluates the strength of a password based on several criteria:
    - Length at least 8 characters
    - Contains at least one uppercase letter
    - Contains at least one lowercase letter
    - Contains at least one digit
    - Contains at least one special character
    """
    criteria = {
        "length": len(password) >= 8,
        "uppercase": bool(re.search(r'[A-Z]', password)),
        "lowercase": bool(re.search(r'[a-z]', password)),
        "digit": bool(re.search(r'\d', password)),
        "special": bool(re.search(r'[^A-Za-z0-9]', password))
    }
    
    score = sum(criteria.values())
    
    if score < 3:
        strength = "Weak"
    elif score < 5:
        strength = "Medium"
    else:
        strength = "Strong"
    
    missing = [key for key, met in criteria.items() if not met]
    
    return strength, missing

# Main program
if __name__ == "__main__":
    password = input("Enter a password to check its strength: ")
    strength, missing = check_password_strength(password)
    
    print(f"Password strength: {strength}")
    if missing:
        print("Missing criteria:")
        for crit in missing:
            if crit == "length":
                print("- At least 8 characters")
            elif crit == "uppercase":
                print("- At least one uppercase letter")
            elif crit == "lowercase":
                print("- At least one lowercase letter")
            elif crit == "digit":
                print("- At least one digit")
            elif crit == "special":
                print("- At least one special character")
    else:
        print("Your password meets all criteria!")
