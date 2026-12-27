# Smart Unit Converter

A Python-based command-line application that converts values between different units of length, weight, and temperature.

## Features

- **Length Conversion:** km, m, cm, inch
- **Weight Conversion:** kg, g, lb
- **Temperature Conversion:** Celsius, Fahrenheit, Kelvin
- Handles invalid numeric inputs.
- Validates unit selections.
- Prevents temperatures below absolute zero.
- Provides retry options for invalid inputs.
- Includes automated unit tests using Python's unittest module.

## Technologies Used

- Python 3
- unittest

## Project Structure

```text
smart_unit_converter/
│
├── unit_converter.py
├── test_converter.py
└── README.md
```

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code or terminal.
3. Run the application:

```bash
python unit_converter.py
```

## Run Automated Tests

```bash
python -m unittest -v
```

## Sample Conversion

```text
===== SMART UNIT CONVERTER =====
1. Length
2. Weight
3. Temperature
4. Quit

Enter your choice: 1

--- Length Converter ---
Enter value: 2.5
Convert from (km, m, cm, inch): km
Convert to (km, m, cm, inch): m

Result: 2500.0 m
```

## Author

Sanidhya Mishra