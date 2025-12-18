# <!-- Mini project- 17 December 2025 
# Write a Python program that continuously asks the user for two numbers and an operator (`+`, `-`, `*`, `/`). 

# The program should handle the following errors:
# 1. Invalid number input (e.g., inputting a string instead of a number).
# 2. Division by zero.
# 3. Invalid operator (i.e., operator not in `+`, `-`, `*`, `/`).
# The program should display the result of the operation if valid inputs are provided -->

while True:
    try:
        print("q to quit and enter to continue")
        start = input("")

        if start != "q":    
            a = int(input("First Number: "))
            b = int(input("Second Number: "))
            operator = input("Operator: ")

            if operator == "+":
                print(a+b)

            elif operator == "-":
                print(a-b)

            elif operator == "*":
                print(a*b)

            elif operator == "/":
                print(a/b)
            
            else:
                print("Invalid Operator")

        else:
            print("Game Ended")
            break

    except ZeroDivisionError:
        print("Cannot be divided by zero")

    except ValueError:
        print("Quit because of invalid text")


# print("Hello world")



