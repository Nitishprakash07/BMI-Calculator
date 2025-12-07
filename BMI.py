# BMI Calculator

def calculate_bmi_metric(weight, height):
        height_in_meters = height / 100    # convert height to meters(cm -> m)
        bmi = weight / (height_in_meters ** 2)
        return round(bmi, 2)

def calculate_bmi_imperial(weight, height):
        # pounds and inches -> convert to kg and meters
        weight_kg = weight * 0.45359237
        height_m = height * 0.0254
        bmi = weight_kg / (height_m ** 2)
        return round(bmi, 2)

def bmi_category(bmi):
        if bmi < 18.5:
                return "Underweight"
        elif bmi < 25:
                return "Normal weight"
        elif bmi < 30:
                return "Overweight"
        else:
                return "Obese"
        
def calculate_bmi():
        print("\n---------Choose Measurement system --------")
        print("1. Metric (kg, cm)")
        print("2. Imperial (lbs, inches)")


        try:
                choice = int(input("Enter your choice (1 or 2): "))

                if choice == 1:
                        print("You chose Metric system.")
                        weight = float(input("Enter your weight in kg: "))
                        height = float(input("Enter your height in cm: "))
                        bmi = calculate_bmi_metric(weight, height)

                elif choice == 2:
                        print("You chose Imperial system.")
                        weight = float(input("Enter your weight in lbs: "))
                        height = float(input("Enter your height in inches: "))
                        bmi = calculate_bmi_imperial(weight, height)

                else:
                        print("Invalid choice! Please enter 1 or 2.")
                        return

                if weight <= 0 or height <= 0:
                        print("Weight and height must be greater than 0!")
                        return
                
                else:
                        category = bmi_category(bmi)
                        print(f"Your BMI is: {bmi}")
                        print(f"Your category is: {category}")

        except ValueError:
                print("Invalid input! Please enter numbers only.")

def main_menu():
        while True:
                print("\n================================")
                print("          BMI Calculator         ")
                print("================================")
                print("1. Calculate BMI")
                print("2. Exit")

                try:
                        option = int(input("Enter your choice (1 or 2): "))

                        if option == 1:
                                calculate_bmi()
                        elif option == 2:
                                print("\nThank you for using the BMI Calculator. Goodbye!")
                                break
                        else:
                                print("Invalid choice! Please enter 1 or 2.")
                except ValueError:
                        print("Invalid input! Please enter a number.")

# start program
main_menu()