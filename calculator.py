def calculate(a, op, b):
    if op == '+': return a + b
    if op == '-': return a - b
    if op == '*': return a * b
    if op == '/':
        if b == 0:
            return "Error: Division by zero"
        return a / b
    return "Error: Invalid operator"


def convert_unit(value, unit):
    conversions = {
        'km':  (value * 0.621371, f"{value} km = {value * 0.621371:.4f} miles"),
        'mi':  (value / 0.621371, f"{value} miles = {value / 0.621371:.4f} km"),
        'c':   (value * 9/5 + 32, f"{value}°C = {value * 9/5 + 32:.2f}°F"),
        'f':   ((value - 32) * 5/9, f"{value}°F = {(value - 32) * 5/9:.2f}°C"),
    }
    if unit in conversions:
        return conversions[unit][1]
    return "Error: Unknown unit"


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Invalid input. Please enter a number.")


def calculator_menu():
    operators = ('+', '-', '*', '/')
    a = get_number("  Enter first number: ")
    while True:
        op = input(f"  Enter operator {operators}: ").strip()
        if op in operators:
            break
        print(f"  Invalid operator. Choose from {operators}.")
    b = get_number("  Enter second number: ")
    result = calculate(a, op, b)
    print(f"  Result: {a} {op} {b} = {result}")


def converter_menu():
    units = {'1': 'km', '2': 'mi', '3': 'c', '4': 'f'}
    labels = {
        '1': 'Kilometers → Miles',
        '2': 'Miles → Kilometers',
        '3': 'Celsius → Fahrenheit',
        '4': 'Fahrenheit → Celsius',
    }
    print("  Conversion options:")
    for key, label in labels.items():
        print(f"    {key}. {label}")
    while True:
        choice = input("  Choose (1-4): ").strip()
        if choice in units:
            break
        print("  Invalid choice. Enter 1, 2, 3, or 4.")
    value = get_number("  Enter value: ")
    print(" ", convert_unit(value, units[choice]))


def main():
    print("=" * 40)
    print("  Interactive Calculator & Unit Converter")
    print("=" * 40)
    menu = {'1': 'Calculator', '2': 'Unit Converter', '3': 'Exit'}
    while True:
        print("\n  Main Menu:")
        for key, label in menu.items():
            print(f"    {key}. {label}")
        choice = input("  Choose (1-3): ").strip()
        if choice == '1':
            calculator_menu()
        elif choice == '2':
            converter_menu()
        elif choice == '3':
            print("  Goodbye!")
            break
        else:
            print("  Invalid choice. Enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
