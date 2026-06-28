# ============================================================
#  Chapter 7 - Loops
#  Run me with:   py ch07_loops.py
# ============================================================
#
#  A LOOP makes the computer repeat instructions for you,
#  so you don't have to copy the same line over and over.
#  Read the comments, then read the code under each one.
#  (This file never asks for input and never loops forever.)


# ----- 1. A for loop with range(n) --------------------------
# range(5) gives the numbers 0, 1, 2, 3, 4 (it STOPS BEFORE 5).
# The indented line under "for" runs once for each number.
print("Counting with range(5):")
for i in range(5):
    print("  i is", i)


# ----- 2. range(start, stop) --------------------------------
# Two numbers: start at the first, stop BEFORE the second.
# range(1, 6) gives 1, 2, 3, 4, 5  (not 6).
print("Counting from 1 to 5:")
for n in range(1, 6):
    print("  n is", n)


# ----- 3. range(start, stop, step) --------------------------
# A third number is the STEP - how big a jump to take each time.
# range(0, 11, 2) counts in twos: 0, 2, 4, 6, 8, 10.
print("Counting in twos:")
for n in range(0, 11, 2):
    print("  n is", n)


# ----- 4. Looping over a list -------------------------------
# A for loop can walk through the items of a list, one by one.
fruits = ["apple", "mango", "banana"]
for fruit in fruits:
    print("I like", fruit)


# ----- 5. Looping over a string -----------------------------
# It can also walk through each letter of a string.
print("Letters in 'Hi!':")
for letter in "Hi!":
    print("  ", letter)


# ----- 6. The 5 times-table with a for loop -----------------
# 5 * n for n going from 1 to 10. We print it neatly.
print("The 5 times-table:")
for n in range(1, 11):
    print("  5 x", n, "=", 5 * n)


# ----- 7. Building up an answer: sum 1 + 2 + ... + 100 ------
# Start the total at 0, then add each number to it.
total = 0
for n in range(1, 101):
    total = total + n          # add this number to the running total
print("The sum of 1 to 100 is", total)   # the answer is 5050


# ----- 8. A small while countdown ---------------------------
# A while loop repeats WHILE the condition is True.
# We make "count" get smaller each time so the loop will END.
print("Countdown:")
count = 3
while count > 0:
    print("  ", count)
    count = count - 1          # this is what stops the loop!
print("  Lift off!")


# ----- 9. break - stop the loop early -----------------------
# break jumps right out of the loop, even if it isn't finished.
print("Stopping at 4 with break:")
for n in range(1, 100):
    if n == 4:
        break                  # stop the whole loop here
    print("  ", n)


# ----- 10. continue - skip to the next round ----------------
# continue skips the rest of THIS round and goes to the next.
print("Skipping 3 with continue:")
for n in range(1, 6):
    if n == 3:
        continue               # skip printing 3
    print("  ", n)


# ----- Your turn! -------------------------------------------
# Change the 5 in the times-table to your favourite number,
# or make the countdown start at 10, then run the file again.
# for n in range(1, 11):
#     print("7 x", n, "=", 7 * n)
