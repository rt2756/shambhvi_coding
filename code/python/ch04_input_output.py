# ============================================================
#  Chapter 4 - Talking to the User
#  Run me with:   py ch04_input_output.py
# ============================================================
#
#  This program is INTERACTIVE - it will ask you questions and
#  wait for you to type an answer and press Enter.
#
#  Example inputs you can try (type these one per line):
#      Sam
#      12
#
#  You can even feed the answers in automatically from the
#  command line, like this:
#      printf 'Sam\n12\n' | py ch04_input_output.py
#
#  Read the comments and the code under each one to learn how it works.


# ----- 1. input() asks a question and waits ------------------
# Whatever the user types is handed back and stored in a variable.
# The text inside the brackets is the "prompt" - a friendly message.
name = input("What is your name? ")
print("Hello,", name)


# ----- 2. input() ALWAYS gives back text (a string) ----------
# Even if the user types digits, Python sees them as text.
# So we must CONVERT the text into a number before doing maths.
# int(...) turns text like "12" into the whole number 12.
age = int(input("How old are you? "))


# ----- 3. Now that age is a real number, we can do maths -----
# age + 1 works correctly because age is a number, not text.
next_age = age + 1


# ----- 4. f-strings make nice output -------------------------
# Put an "f" just before the quote, then drop variables into { }.
# Python swaps {name} for the name and works out {age + 1} for you.
print(f"Nice to meet you, {name}!")
print(f"Next year you will be {next_age} years old.")


# ----- 5. A tiny reminder about the common mistake -----------
# If we had NOT converted, "5" + "5" would give "55", not 10.
# Below we show this on purpose so you can see it happen.
five = "5"
print("Joining text '5' + '5' gives:", five + five)   # shows 55, not 10


# ----- 6. A friendly closing line ----------------------------
print("-----------------------------")
print("   Thanks for chatting with me!")
print("-----------------------------")


# ----- Your turn! -------------------------------------------
# Try adding another question below, for example ask for the
# user's favourite number and print double of it:
# fav = int(input("What is your favourite number? "))
# print(f"Double your number is {fav * 2}")
