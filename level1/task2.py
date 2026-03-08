def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9


def main():
    print("Temperature Conversion Program")
    print("-" * 40)

    # Get temperature value from user
    try:
        temperature = float(input("Enter temperature value: "))

    except ValueError:
        print("Invalid input. Please enter a valid number.")

    # Get unit of measurement from user
    
    unit = input("Enter unit (C for Celsius, F for Fahrenheit): ").upper()
    if unit not in ['C', 'F']:
        print("Invalid unit. Please enter 'C' or 'F'.")

    # Perform conversion and display result
    if unit == 'C':
        converted_temp = celsius_to_fahrenheit(temperature)
        print(f"{temperature}°C = {converted_temp:.2f}°F")
    else:
        converted_temp = fahrenheit_to_celsius(temperature)
        print(f"{temperature}°F = {converted_temp:.2f}°C")


if __name__ == "__main__":
    main()
