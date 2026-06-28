# ============================================================
#  Chapter 2 - Variables
#  Run me with:   py ch02_variables.py
# ============================================================
#
#  A VARIABLE is a labelled box that stores a value.
#  You make one with:   name = value
#  Python works out the RIGHT side, then puts it in the box
#  named on the LEFT side.
#
#  Read every comment, then read the line of code under it.


# ----- 1. Making variables ----------------------------------
# On the left is the box's name, on the right is what goes inside.
name = "Aanya"
age = 13

# Now we can use those boxes. No quotes around name/age,
# so Python shows what is INSIDE the boxes.
print("Name:", name)
print("Age:", age)


# ----- 2. Using variables in maths --------------------------
# Python looks inside the boxes and does the sum for us.
price = 50
quantity = 3
print("Total cost:", price * quantity)   # 50 * 3 = 150

# Work out the age next year by adding 1 to the age box.
print("Next year you will be", age + 1)


# ----- 3. A variable can be CHANGED later -------------------
# The box only holds one value at a time. A new value replaces the old.
score = 0
print("Start score:", score)

score = 10           # the old 0 is gone, now the box holds 10
print("After level:", score)

# Use the box's OWN value to make a new one (this adds a point).
score = score + 1    # right side first: 10 + 1 = 11, then store 11
print("After a point:", score)


# ----- 4. Clear names are better than x ---------------------
# A good name tells you what is inside the box.
temperature = 32
print("It is", temperature, "degrees today")


# ----- 5. Swapping two variables in one line ----------------
# a, b = b, a  trades the two boxes at the same time.
a = 1
b = 2
print("Before swap:", a, b)
a, b = b, a
print("After swap: ", a, b)


# ----- 6. A tiny program using everything -------------------
print("-----------------------------")
print("Player:", name)
print("Age:", age, " Score:", score)
print("-----------------------------")


# ----- Your turn! -------------------------------------------
# Try changing the name and age at the top, or add your own box below,
# then run the file again to see what happens.
# favourite_game = "chess"
# print("Favourite game:", favourite_game)
