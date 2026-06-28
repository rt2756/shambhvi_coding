# ============================================================
#  Chapter 6 - Making Decisions
#  Run me with:   py ch06_decisions.py
# ============================================================
#
#  Lines that start with a "#" are COMMENTS - notes for humans.
#  Python ignores them. This file uses fixed values, so it runs
#  the same way every time. Change the numbers and run it again!


# ----- 1. A simple if --------------------------------------
# An "if" runs the indented lines ONLY when the test is true.
# The line ends with a colon ":" and the block under it is
# pushed in by 4 spaces (an "indent").
age = 13
if age >= 13:
    print("You are a teenager!")


# ----- 2. Comparison operators -----------------------------
# These compare two values and give True or False.
#   ==  equal        !=  not equal
#   <   less than     >   greater than
#   <=  less or equal >=  greater or equal
print("5 == 5 is", 5 == 5)      # True
print("7 > 10 is", 7 > 10)      # False
print("4 <= 4 is", 4 <= 4)      # True

# WATCH OUT:  =  stores a value,   ==  compares two values.
#   age = 13   puts 13 into age
#   age == 13  asks "is age the same as 13?"


# ----- 3. if + else ----------------------------------------
# "else" runs when the if test is false. Only ONE of them runs.
marks = 35
if marks >= 33:
    print("You passed!")
else:
    print("Try again next time.")


# ----- 4. if + elif + else: turn marks into a grade --------
# Python checks the tests top to bottom and runs the FIRST
# one that is true, then stops. Put the highest marks first.
marks = 72
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Keep practising")
# With marks = 72 the first true test is marks >= 60 -> Grade C


# ----- 5. Positive, negative, or zero ----------------------
number = -4
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# ----- 6. Combining conditions with and / or / not ---------
# and -> both must be true
# or  -> at least one must be true
# not -> flips true to false
age = 15
has_ticket = True
if age >= 12 and has_ticket:
    print("You can watch the movie.")

day = "Sunday"
if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")

is_raining = False
if not is_raining:
    print("Let's go outside!")


# ----- Your turn! ------------------------------------------
# Instead of fixing marks above, you could ask the user to type it:
#
#     marks = int(input("Enter your marks: "))
#
# input() always gives TEXT, so int(...) turns it into a number
# you can compare. Try it on your own computer!
# print("Done - now change a number above and run me again.")
