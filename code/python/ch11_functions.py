# ============================================================
#  Chapter 11 - Functions
#  Run me with:   py ch11_functions.py
# ============================================================
#
#  A FUNCTION is a reusable, named block of code.
#  You BUILD it once with "def", then CALL it as many times as you like.
#  This file defines a few small functions and then calls them.
#  It is non-interactive: just run it and watch the output.


# ----- 1. A function with no input ---------------------------
# "def" builds the function. The indented lines are its body.
# Nothing runs until we CALL it lower down with greet_world().
def greet_world():
    print("Hello there!")

# Now we CALL it. This is the moment the body actually runs.
greet_world()


# ----- 2. A function with a parameter ------------------------
# "name" is a PARAMETER: an empty slot we fill in when calling.
def greet(name):
    print("Hello,", name)

# The values we pass in ("Sam", "Priya") are called ARGUMENTS.
greet("Sam")
greet("Priya")


# ----- 3. return hands a value BACK ---------------------------
# Unlike print (which only shows), return gives us a value to use.
def add(a, b):
    return a + b

# We catch the returned value in a variable, then use it.
total = add(5, 3)
print("The total is", total)        # The total is 8
print("Doubled total:", total * 2)  # we can keep using it: 16


# ----- 4. return vs print ------------------------------------
# double_show only SHOWS the answer (you cannot reuse it).
def double_show(n):
    print(n * 2)

# double_give RETURNS the answer (you can reuse it).
def double_give(n):
    return n * 2

double_show(4)                 # shows 8
result = double_give(4)        # result is now 8
print("result + 1 =", result + 1)   # result + 1 = 9


# ----- 5. Default parameter values ---------------------------
# If no name is given, Python uses the default "friend".
def greet_default(name="friend"):
    print("Hello,", name)

greet_default("Maya")          # Hello, Maya
greet_default()                # Hello, friend


# ----- 6. area() returns length * width ----------------------
# Returning (not printing) lets us use the area in more sums.
def area(length, width):
    return length * width

print("Area of 4 x 5:", area(4, 5))        # 20
print("Two such rooms:", area(4, 5) * 2)   # 40


# ----- 7. is_even() returns True or False --------------------
# % gives the remainder; a number is even when remainder is 0.
def is_even(n):
    return n % 2 == 0

print("Is 10 even?", is_even(10))   # True
print("Is 7 even? ", is_even(7))    # False

# Because it returns True/False, it fits straight into an if.
number = 8
if is_even(number):
    print(number, "is even")
else:
    print(number, "is odd")


# ----- Your turn! -------------------------------------------
# Try writing your own function below, then call it.
# def triple(n):
#     return n * 3
# print(triple(5))
