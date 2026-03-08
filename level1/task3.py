def is_valid_email(email):
    """
    Validates whether a given string is a valid email address.

    Checks for:
    - Presence of exactly one "@" symbol
    - Non-empty local part (before @)
    - Non-empty domain (after @)
    - Domain contains at least one dot
    - Non-empty top-level domain (after the last dot)
    - Valid characters in email

    Args:
        email (str): The email address to validate

    Returns:
        bool: True if email is valid, False otherwise
    """
    # Check if email is empty or not a string
    if not email:
        return False

    # Check if email contains exactly one @ symbol
    if email.count('@') != 1:
        return False

    # Split email into local and domain parts
    local_part, domain_part = email.split('@')

    # Check if local part is not empty
    if not local_part or len(local_part) == 0:
        return False

    # Check if domain part is not empty
    if not domain_part or len(domain_part) == 0:
        return False

    # Check if domain contains at least one dot
    if '.' not in domain_part:
        return False

    # Check if domain doesn't start or end with a dot
    if domain_part.startswith('.') or domain_part.endswith('.'):
        return False

    # Check if local part doesn't start or end with a dot
    if local_part.startswith('.') or local_part.endswith('.'):
        return False

    # Split domain on dots
    domain_parts = domain_part.split('.')

    # Check if any part is empty (from consecutive dots like "example..com")
    if any(part == '' for part in domain_parts):
        return False

    # Check if TLD (last part) is not empty and has at least 2 characters
    tld = domain_parts[-1]
    if len(tld) < 2:
        return False

    # Check for valid characters (alphanumeric, dots, hyphens, underscores)
    # Local part can contain: alphanumeric, dots, hyphens, underscores
    valid_local_chars = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-')
    if not all(char in valid_local_chars for char in local_part):
        return False

    # Domain can contain: alphanumeric, dots, hyphens (but not starting with hyphen)
    valid_domain_chars = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.-')
    if not all(char in valid_domain_chars for char in domain_part):
        return False

    # Check if any domain label starts or ends with hyphen
    for label in domain_parts:
        if label.startswith('-') or label.endswith('-'):
            return False

    return True


# Example usage
if __name__ == "__main__":
    email = input("Enter email address: ")
    if is_valid_email(email):
        print(f"'{email}' is a valid email address.")
    else:
        print(f"'{email}' is not a valid email address.")
