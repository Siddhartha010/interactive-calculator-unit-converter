# Interactive Calculator & Unit Converter

A beginner-friendly CLI program built in Python that handles arithmetic operations and unit conversions — no external libraries required.

## Features

- **Calculator** — addition, subtraction, multiplication, division (with division-by-zero protection)
- **Unit Converter** — km ↔ miles, Celsius ↔ Fahrenheit
- **Input validation** — all inputs are validated with `while` loops; invalid entries prompt the user to try again

## Requirements

- Python 3.x

## How to Run

```bash
python calculator.py
```

## Usage

On launch you'll see the main menu:

```
========================================
  Interactive Calculator & Unit Converter
========================================

  Main Menu:
    1. Calculator
    2. Unit Converter
    3. Exit
  Choose (1-3):
```

### Calculator

Enter two numbers and an operator (`+`, `-`, `*`, `/`):

```
  Enter first number: 10
  Enter operator ('+', '-', '*', '/'): /
  Enter second number: 3
  Result: 10.0 / 3.0 = 3.3333333333333335
```

### Unit Converter

Choose a conversion type, then enter a value:

```
  Conversion options:
    1. Kilometers → Miles
    2. Miles → Kilometers
    3. Celsius → Fahrenheit
    4. Fahrenheit → Celsius
  Choose (1-4): 1
  Enter value: 100
  100 km = 62.1371 miles
```

## Project Structure

```
calculator.py   # All logic in a single file
README.md
```

## Functions

| Function | Description |
|---|---|
| `calculate(a, op, b)` | Performs arithmetic on two numbers |
| `convert_unit(value, unit)` | Converts between km/miles and °C/°F |
| `get_number(prompt)` | Validates and returns a numeric input |
| `calculator_menu()` | Handles the calculator flow |
| `converter_menu()` | Handles the unit converter flow |
| `main()` | Entry point and main menu loop |
