def convert_length(value, from_unit, to_unit):
    """Convert weight between kg, g and lb."""

    to_meters = {
        "km": 1000,
        "m": 1,
        "cm": 0.01,
        "inch": 0.0254

    }


    if from_unit not in to_meters or to_unit not in to_meters:
        raise ValueError("Unknown unit")

    meters = value* to_meters[from_unit]
    result = meters / to_meters[to_unit]

    return round(result, 4)

def convert_weight(value, from_unit, to_unit):
    """Convert weight between kg, g and lb."""

    to_kg = {
        "kg": 1,
        "g" : 0.001,
        "lb": 0.45359237
    }

    if from_unit not in to_kg or to_unit not in to_kg:
        raise ValueError("Unknown weight unit")

    kilograms = value * to_kg[from_unit]

    result = kilograms/ to_kg[to_unit]

    return round(result, 4)


def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between Celsius, Fahrenheit and Kelvin."""

    if from_unit not in ["C", "F", "K"] or to_unit not in ["C", "F", "K"]:
        raise ValueError("Unknown temperature unit")

    minimum = {
        "C": -273.15,
        "F": -459.67,
        "K": 0
    }

    if value < minimum[from_unit]:
        raise ValueError("Temperature is below absolute zero")

    # Convert input temperature to Kelvin
    if from_unit == "C":
        kelvin = value + 273.15
    elif from_unit == "F":
        kelvin = (value - 32) * 5 / 9 + 273.15
    else:
        kelvin = value

    # Convert Kelvin to target unit
    if to_unit == "C":
        result = kelvin - 273.15
    elif to_unit == "F":
        result = (kelvin - 273.15) * 9 / 5 + 32
    else:
        result = kelvin

    return round(result, 4)

def get_number():
    while True:
        try:
            value = float(input("Enter value:"))
            return value
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def get_unit(prompt, valid_units):
    while True:
        unit = input(prompt).strip().lower()

        if valid_units == ["C", "F", "K"]:
            unit = unit.upper()

        if unit in valid_units:
            return unit
        else: 
            print("Invalid unit! Please choose from:", valid_units)

def main():
    while True:
        print("\n===== SMART UNIT CONVERTER =====")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                print("\n--- Length Converter ---")

                value = get_number()
                from_unit = get_unit("Convert from (km, m, cm, inch): ", ["km", "m", "cm", "inch"])
                to_unit = get_unit("Convert to (km, m, cm, inch): ", ["km", "m", "cm", "inch"]) 

                result = convert_length(value, from_unit, to_unit)

                print("Result:", result, to_unit)

            except ValueError as e:
                print("Error:", e)
                print("Please try again.")

        elif choice == "2":
            try:
                print("\n--- Weight Converter ---")

                value = get_number()
                from_unit = get_unit("Convert from (kg, g, lb): ", ["kg", "g", "lb"])
                to_unit = get_unit("Convert to (kg, g, lb): ", ["kg", "g", "lb"])

                result = convert_weight(value, from_unit, to_unit)

                print("Result:", result, to_unit)

            except ValueError as e:
                print("Error:", e)
                print("Please try again.")

        elif choice == "3":
            try:
                print("\n--- Temperature Converter ---")

                value = get_number()
                from_unit = get_unit("Convert from (C, F, K): ", ["C", "F", "K"])
                to_unit = get_unit("Convert to (C, F, K): ", ["C", "F", "K"])

                result = convert_temperature(value, from_unit, to_unit)

                print("Result:", result, to_unit)

            except ValueError as e:
                print("Error:", e)
                print("Please try again.")

        elif choice == "4":
            print("Thank you for using Smart Unit Converter!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
