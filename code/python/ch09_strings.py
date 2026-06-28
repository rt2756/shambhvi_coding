# ============================================================
#  Chapter 9 - Working with Text (Strings)
#  Run me with:   py ch09_strings.py
# ============================================================
#
#  A STRING is just text: a row of characters inside "quotes".
#  This file shows how to look inside a string, cut it up,
#  search it, change it, and join it together.
#
#  This program is NON-INTERACTIVE: it uses a fixed sample
#  string, so it just runs top to bottom and prints the results.


# ----- 0. Our sample string --------------------------------
# We will play with this one string all the way through.
word = "PYTHON"
print("Our word is:", word)
print("-----------------------------")


# ----- 1. Index: pick out one character ---------------------
# Counting starts at 0, so the FIRST character is [0].
print("First character  [0] :", word[0])    # P
print("Second character [1] :", word[1])    # Y
print("Last character  [-1] :", word[-1])   # N  (negative counts from the end)
print("-----------------------------")


# ----- 2. len(): how many characters? -----------------------
# Spaces would count too, but our word has none.
print("Length of word:", len(word))         # 6
print("-----------------------------")


# ----- 3. Slicing: grab a piece [start:stop] ----------------
# Python gives characters from start UP TO BUT NOT INCLUDING stop.
print("word[0:3] :", word[0:3])   # PYT
print("word[2:5] :", word[2:5])   # THO
print("word[:3]  :", word[:3])    # PYT  (blank start means 'from the beginning')
print("word[3:]  :", word[3:])    # HON  (blank stop  means 'to the end')
print("-----------------------------")


# ----- 4. Looping over each character -----------------------
# A for loop walks through the characters one at a time.
print("Letters one by one:")
for ch in word:
    print("  ", ch)
print("-----------------------------")


# ----- 5. upper() and lower(): change the case --------------
# These give back a NEW string; the original 'word' is unchanged.
greeting = "Hello"
print("upper():", greeting.upper())   # HELLO
print("lower():", greeting.lower())   # hello
print("-----------------------------")


# ----- 6. strip(): remove spaces at the ends ----------------
messy = "   extra spaces   "
print("Before strip:", messy, "<end")
print("After  strip:", messy.strip(), "<end")
print("-----------------------------")


# ----- 7. replace(old, new): swap a piece -------------------
sentence = "I like cats"
print("replace:", sentence.replace("cats", "dogs"))   # I like dogs
print("-----------------------------")


# ----- 8. split(): sentence -> list of words ----------------
line = "one two three four"
words = line.split()
print("Word list :", words)          # ['one', 'two', 'three', 'four']
print("Word count:", len(words))     # 4
print("-----------------------------")


# ----- 9. 'in': is a piece inside the string? ---------------
# This gives back True or False.
print("'cat' in 'category' :", "cat" in "category")   # True
print("'dog' in 'category' :", "dog" in "category")   # False
print("-----------------------------")


# ----- 10. Joining with + and repeating with * --------------
first = "Aryan"
last = "Sharma"
full = first + " " + last            # the " " adds a space in the middle
print("Joined:", full)
print("Repeat:", "ha" * 3)           # hahaha
print("Line  :", "=" * 20)           # a line of 20 equals signs
print("-----------------------------")


# ----- 11. f-strings: the tidy way to mix text and values ---
name = "Meera"
age = 12
print(f"{name} is {age} years old")
print(f"Next year {name} will be {age + 1}")
print(f"Shouting the name: {name.upper()}")
print("-----------------------------")


# ----- 12. A mini program using several ideas ---------------
sample = "  the quick brown fox  "
clean = sample.strip()
parts = clean.split()
print("Cleaned sentence:", clean)
print("Number of words :", len(parts))
print("In capitals     :", clean.upper())


# ----- Your turn! -------------------------------------------
# Try changing 'word' at the top to your own name and run again.
# What does word[-1] show now? How long is your name?
