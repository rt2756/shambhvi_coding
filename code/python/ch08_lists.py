# ============================================================
#  Chapter 8 - Lists
#  Run me with:   py ch08_lists.py
# ============================================================
#
#  A LIST holds many values in one variable, kept in order.
#  This file is non-interactive: just run it top to bottom and
#  read the comments next to each line.


# ----- 1. Making a list -------------------------------------
# Put values inside square brackets [ ], separated by commas.
fruits = ["apple", "banana", "cherry"]
print("My fruits:", fruits)


# ----- 2. The index: reaching one item ----------------------
# Python counts positions starting at 0, NOT 1.
print("First fruit :", fruits[0])    # apple
print("Second fruit:", fruits[1])    # banana
print("Third fruit :", fruits[2])    # cherry

# Negative numbers count from the END.
print("Last fruit  :", fruits[-1])   # cherry


# ----- 3. How many items? len() -----------------------------
print("Number of fruits:", len(fruits))


# ----- 4. Changing an item ----------------------------------
# Assign a new value to a position to replace it.
fruits[1] = "mango"
print("After change:", fruits)       # ['apple', 'mango', 'cherry']


# ----- 5. Adding items --------------------------------------
# .append(x) adds to the END of the list.
fruits.append("orange")
print("After append:", fruits)

# .insert(i, x) slips an item in at position i.
fruits.insert(0, "grape")
print("After insert:", fruits)       # grape is now first


# ----- 6. Removing items ------------------------------------
# .remove(x) deletes the item that equals x.
fruits.remove("mango")
print("After remove:", fruits)

# .pop() removes the LAST item and gives it back to you.
taken = fruits.pop()
print("Popped off  :", taken)
print("After pop   :", fruits)


# ----- 7. Slicing: a chunk of the list ----------------------
# list[start:stop] -> from start up to (not including) stop.
letters = ["a", "b", "c", "d", "e"]
print("Slice [1:3] :", letters[1:3])   # ['b', 'c']


# ----- 8. Checking membership with 'in' ---------------------
if "apple" in fruits:
    print("Yes, we still have apples!")
if "mango" not in fruits:
    print("Mango is gone.")


# ----- 9. Looping over a list -------------------------------
print("---- Looping over fruits ----")
for fruit in fruits:
    print("I like", fruit)


# ----- 10. enumerate(): index AND item ----------------------
print("---- A numbered menu ----")
for i, fruit in enumerate(fruits):
    print(i, "-", fruit)


# ----- 11. Number lists: sum, min, max, sorted --------------
# Let's compute something useful: a total of test scores.
scores = [10, 25, 7, 42, 16]
print("---- Score report ----")
print("Scores       :", scores)
print("Total        :", sum(scores))
print("Lowest       :", min(scores))
print("Highest      :", max(scores))
print("Sorted        :", sorted(scores))

# The average = total divided by how many scores there are.
average = sum(scores) / len(scores)
print("Average      :", average)


# ----- Your turn! -------------------------------------------
# Try adding your own score with scores.append(...),
# or change a fruit, then run the file again to see what happens.
# scores.append(30)
