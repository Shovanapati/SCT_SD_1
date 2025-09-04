def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def celsius_to_kelvin(celsius):
    return celsius + 273.15

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def fahrenheit_to_kelvin(fahrenheit):
    return (fahrenheit - 32) * 5/9 + 273.15

def kelvin_to_celsius(kelvin):
    return kelvin - 273.15

def kelvin_to_fahrenheit(kelvin):
    return (kelvin - 273.15) * 9/5 + 32

def temperature_converter():
    print("Temperature Converter")
    print("Choose the input scale:")
    print("1. Celsius (C)")
    print("2. Fahrenheit (F)")
    print("3. Kelvin (K)")

    choice = input("Enter your choice (1/2/3): ").upper()
    try:
        temp_value = float(input("Enter the temperature value: "))
    except ValueError:
        print("Invalid temperature value. Please enter a number.")
        return

    if choice == '1' or choice == 'C':
        print(f"{temp_value}°C is:")
        print(f"{celsius_to_fahrenheit(temp_value):.2f}°F")
        print(f"{celsius_to_kelvin(temp_value):.2f}K")
    elif choice == '2' or choice == 'F':
        print(f"{temp_value}°F is:")
        print(f"{fahrenheit_to_celsius(temp_value):.2f}°C")
        print(f"{fahrenheit_to_kelvin(temp_value):.2f}K")
    elif choice == '3' or choice == 'K':
        print(f"{temp_value}K is:")
        print(f"{kelvin_to_celsius(temp_value):.2f}°C")
        print(f"{kelvin_to_fahrenheit(temp_value):.2f}°F")
    else:
        print("Invalid choice. Please select C, F, or K.")

if _name_ == "_main_":
    temperature_converter()