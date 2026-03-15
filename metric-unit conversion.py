def main_menu():
    while True:
        print('========== MAIN MENU ==========')
        print('1. Metric Conversion\n2. Unit Prefix Conversion\n3. Exit')
        
        try:
            option = int(input("Choose an option: "))
        except ValueError:
            print("Enter a valid number.")
            continue

        if option == 1:
            metric_menu()
        elif option == 2:
            unit_menu()    
        elif option == 3:
            print("See you!")
            break
        else:
            print("Please choose 1, 2 or 3.")

def inches_to_cm(value):
    return value * 2.54

def cm_to_inches(value):
    return value / 2.54

def miles_to_km(value):
    return value * 1.60934

def km_to_miles(value):
    return value / 1.60934

def ounces_to_grams(value):
    return value * 28.3495

def grams_to_ounces(value):
    return value / 28.3495

def metric_menu():
    while True:
        print("========== METRIC CONVERSIONS ==========")
        print("1. Inches --> Centimeters\n2. Centimeters --> Inches\n3. Miles --> Kilometers\n4. Kilometers --> Miles\n5. Ounces --> Grams\n6. Grams --> Ounces\n7. Back to Main Menu")

        try:
            option2 = int(input("Choose an option: "))
        except ValueError:
            print("Enter a valid number.")
            continue

        if 1 <= option2 <= 6:
            try:
                value1 = float(input("Enter the value: "))
            except ValueError:
                print("Enter a valid number.")
                continue

            if option2 == 1:
                result = inches_to_cm(value1)
            elif option2 == 2:
                result = cm_to_inches(value1)
            elif option2 == 3:
                result = miles_to_km(value1)
            elif option2 == 4:
                result = km_to_miles(value1)
            elif option2 == 5:
                result = ounces_to_grams(value1)
            elif option2 == 6:
                result = grams_to_ounces(value1)

            print("Result:", result)
        elif option2 == 7:
            break
        else:
            print("Enter a number between 1-7.")

def unit_menu():
    while True:
        print("========== UNIT PREFIX CONVERSIONS ==========")
        print("1. Convert to centi\n2. Convert to mili\n3. Convert to kilo\n4. Back to Main Menu")
        try:
            option3 = int(input("Choose an option: "))
        except ValueError:
            print("Enter a valid number.")
            continue

        if 1 <= option3 <= 3:
            try:
                value2 = float(input("Enter the value: "))
            except ValueError:
                print("Enter a valid number.")
                continue

            if option3 == 1:
                result = value2 * 100
            elif option3 == 2:
                result = value2 * 1000
            elif option3 == 3:
                result = value2 / 1000

            print("Result:", result)

        elif option3 == 4:
            break
        else:
            print("Please choose 1-4.")
main_menu()
