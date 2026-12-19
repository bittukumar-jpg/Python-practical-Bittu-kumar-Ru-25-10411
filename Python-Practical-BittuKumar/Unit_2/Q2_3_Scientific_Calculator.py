# Name: Bittu Kumar
# ERP: Ru=25-10411
# Unit: 2
# Question Number: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(choice, a, b=None):
    if choice == "1":
        return a + b
    elif choice == "2":
        return a - b
    elif choice == "3":
        return a * b
    elif choice == "4":
        return a / b
    elif choice == "5":
        return a ** b
    elif choice == "6":
        if a < 0:
            raise NegativeSqrtError("Cannot calculate real square root of a negative number.")
        return math.sqrt(a)
    elif choice == "7":
        return math.log(a)
    elif choice == "8":
        return math.sin(math.radians(a))
    elif choice == "9":
        return math.cos(math.radians(a))
    else:
        raise ValueError("Invalid menu choice.")

while True:
    print("\n1.Add  2.Subtract  3.Multiply  4.Divide  5.Power")
    print("6.Square root  7.Natural log  8.Sine  9.Cosine  0.Exit")
    choice = input("Choose operation: ")

    if choice == "0":
        break

    try:
        a = float(input("Enter first number: "))
        b = None
        if choice in {"1", "2", "3", "4", "5"}:
            b = float(input("Enter second number: "))
        result = calculate(choice, a, b)
    except ValueError as error:
        print("Input error:", error)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Number is too large.")
    except NegativeSqrtError as error:
        print("Calculation error:", error)
    except (TypeError, ValueError) as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append((choice, a, b, result))
    finally:
        print("Audit status: Operation attempt completed.")

print("\nValid calculation history:")
for record in history:
    print(record)
