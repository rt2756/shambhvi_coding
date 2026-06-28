# ============================================================
#  Chapter 10 - Dictionaries
#  Run me with:   py ch10_dictionaries.py
# ============================================================
#
#  A dictionary stores KEY -> VALUE pairs, like a real dictionary
#  maps a word to its meaning. Here we build a small marks book.
#
#  This file does NOT ask for input, so it just runs top to bottom.
#  Remember: no emoji inside print() - the console only likes plain text.


# ----- 1. Making a dictionary -------------------------------
# Curly brackets { } hold the pairs. Each pair is  key: value.
marks = {'maths': 90, 'science': 85}
print("Our marks book:", marks)


# ----- 2. Looking up a value by its key ---------------------
# Put the key in square brackets [ ] to get its value.
print("Maths score:", marks['maths'])
print("Science score:", marks['science'])


# ----- 3. Adding and changing values ------------------------
# A NEW key adds a pair. An EXISTING key changes its value.
marks['english'] = 78     # english is new -> this ADDS it
marks['maths'] = 95       # maths exists  -> this CHANGES it
print("After adding english and updating maths:", marks)


# ----- 4. How many subjects? len() --------------------------
# len() counts the key -> value pairs.
print("Number of subjects:", len(marks))


# ----- 5. Safe lookup with .get() ---------------------------
# .get() does not crash if the key is missing.
# It gives back the default you choose (or None if you give none).
print("History (with default):", marks.get('history', 'not taken'))
print("Maths   (with default):", marks.get('maths', 'not taken'))


# ----- 6. Checking keys with 'in' ---------------------------
# 'in' checks the KEYS, and gives back True or False.
print("Is 'maths' a subject? ", 'maths' in marks)
print("Is 'history' a subject?", 'history' in marks)


# ----- 7. Looping over just the keys ------------------------
print("-----------------------------")
print("Subjects in the marks book:")
for subject in marks:
    print("  -", subject)


# ----- 8. Looping over key AND value with .items() ----------
# .items() hands you the subject and its score together.
print("-----------------------------")
print("Subject -> Score:")
for subject, score in marks.items():
    print("  ", subject, "->", score)


# ----- 9. Working out the average score ---------------------
# Add up every score, then divide by how many subjects there are.
total = 0
for subject, score in marks.items():
    total = total + score
average = total / len(marks)
print("-----------------------------")
print("Total of all scores:", total)
print("Average score:", average)


# ----- 10. A tiny phone book --------------------------------
# A dictionary can map names to phone numbers too.
phone = {'Aanya': '98765', 'Rohan': '91234'}
phone['Meera'] = '90000'      # save a new friend
print("-----------------------------")
print("Rohan's number is", phone['Rohan'])
print("I have", len(phone), "numbers saved")


# ----- Your turn! -------------------------------------------
# Try adding your own subject and score to 'marks',
# then run the file again to see the average change.
# marks['computer'] = 88
