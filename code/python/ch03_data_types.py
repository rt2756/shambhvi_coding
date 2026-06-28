# ============================================================
#  Chapter 3 - Data Types
#  Run me with:   py ch03_data_types.py
# ============================================================
#
#  Lines that start with a "#" are COMMENTS.
#  Python ignores them completely - they are notes for humans (you!).
#  Every value in Python has a TYPE: a label saying what kind of thing it is.
#  This file shows the four most common types and how to check them.


# ----- 1. One value of each of the four common types ---------
# A string is text and goes inside quotation marks "like this".
name = "Aarav"

# An int is a whole number - no decimal point, no quotes.
age = 13

# A float is a number WITH a decimal point.
height = 1.4

# A bool (boolean) is a yes/no value: only True or False.
likes_python = True


# ----- 2. Print each value next to its type() ----------------
# type(x) tells you what kind of value x is.
# Read the word inside <class '...'> - that is the type name.
print("name   :", name, "->", type(name))     # str   (string)
print("age    :", age, "->", type(age))        # int
print("height :", height, "->", type(height))  # float
print("likes  :", likes_python, "->", type(likes_python))  # bool


# ----- 3. Quotes make it a string, even if it looks like a number
print("-----------------------------")
# 5 (no quotes) is a real number. "5" (in quotes) is just text.
print("type of 5   is", type(5))     # int
print("type of '5' is", type("5"))   # str

# Because of that, they behave very differently:
print("5 + 5     =", 5 + 5)          # numbers add up:   10
print("'5' + '5' =", "5" + "5")      # text gets joined: 55


# ----- 4. int vs float --------------------------------------
print("-----------------------------")
# 3 is a whole number (int). 3.0 has a decimal point, so it is a float.
print("type of 3   is", type(3))     # int
print("type of 3.0 is", type(3.0))   # float

# Dividing with / ALWAYS gives a float, even when it divides evenly.
print("10 / 2 =", 10 / 2)            # 5.0  (a float, not 5)
print("type of 10 / 2 is", type(10 / 2))   # float


# ----- 5. Booleans come from comparisons --------------------
print("-----------------------------")
# Python works out the yes/no answer for you.
print("5 > 3  is", 5 > 3)            # True
print("2 > 9  is", 2 > 9)            # False
print("4 == 4 is", 4 == 4)           # True (== means 'is equal to')
print("type of (5 > 3) is", type(5 > 3))   # bool


# ----- Your turn! -------------------------------------------
# Try changing the values at the top of the file, or add your own
# line below and run the file again to see what type you get.
# print("my own value ->", type("anything you like"))
