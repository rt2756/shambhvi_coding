# ============================================================
#  Chapter 12 - Mini Projects: Simple Calculator
#  Run me with:   py proj_calculator.py
# ============================================================
#
#  Example inputs (a number, then a sign, then another number):
#     printf "6\n*\n7\n" | py proj_calculator.py
#     printf "10\n/\n0\n"  | py proj_calculator.py   (shows the divide-by-zero guard)
#
#  How the calculator works:
#   - Ask for the first number.
#   - Ask for an operation: + - * or /
#   - Ask for the second number.
#   - Use if / elif to do the right sum and print the result.
#   - If the user divides by zero, we warn them instead of crashing.
#  It asks a fixed set of questions, so it ALWAYS ends.


print("-----------------------------------")
print("   SIMPLE CALCULATOR")
print("-----------------------------------")


# ----- 1. Read the two numbers and the operation -------------
# input() reads TEXT, so float(...) turns it into a number that
# can have a decimal point (like 3.5). That way 10 / 4 works nicely.
first = float(input("Enter the first number: "))

# For the operation we keep it as text (a single character).
# .strip() removes any accidental spaces around it.
operation = input("Enter an operation (+, -, *, /): ").strip()

second = float(input("Enter the second number: "))


# ----- 2. Work out the answer with if / elif -----------------
# We check the operation and do the matching maths.
if operation == "+":
    result = first + second
    print("Result:", result)

elif operation == "-":
    result = first - second
    print("Result:", result)

elif operation == "*":
    result = first * second
    print("Result:", result)

elif operation == "/":
    # GUARD: dividing by zero is not allowed in maths, and it would
    # crash the program. So we check for zero BEFORE dividing.
    if second == 0:
        print("Cannot divide by zero! Try a different number.")
    else:
        result = first / second
        print("Result:", result)

else:
    # The user typed something that is not one of our four signs.
    print("Sorry, I do not know the operation:", operation)


print()
print("Thanks for using the calculator!")
