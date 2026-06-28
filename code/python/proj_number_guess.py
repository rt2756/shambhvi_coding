# ============================================================
#  Chapter 12 - Mini Projects: Number Guessing Game
#  Run me with:   py proj_number_guess.py
# ============================================================
#
#  Example inputs (type one number per line when it asks):
#     printf "10\n5\n3\n2\n" | py proj_number_guess.py
#
#  How the game works:
#   - The computer picks a SECRET number from 1 to 20.
#   - You get up to 6 guesses.
#   - After each guess it tells you "too high" or "too low".
#   - If you guess right you win; after 6 tries it reveals the answer.
#  Because the number of guesses is capped at 6, the game ALWAYS ends.


# ----- 1. Bring in the "random" toolbox ----------------------
# "import" loads extra tools that come with Python.
# "random" lets us pick a random number, like rolling a dice.
import random


# ----- 2. Pick the secret number -----------------------------
# random.randint(1, 20) gives a whole number from 1 to 20 (both included).
secret = random.randint(1, 20)

# How many guesses the player is allowed.
max_tries = 6

print("-----------------------------------")
print("   NUMBER GUESSING GAME")
print("-----------------------------------")
print("I am thinking of a number from 1 to 20.")
print("You have", max_tries, "guesses. Good luck!")
print()


# ----- 3. A flag to remember if the player won ---------------
# We start by assuming the player has NOT won yet.
won = False


# ----- 4. Loop once for each guess ---------------------------
# range(1, max_tries + 1) counts 1, 2, 3, 4, 5, 6.
# "guess_number" is which try we are on (1st, 2nd, ...).
for guess_number in range(1, max_tries + 1):

    # Ask the player for a guess. input() always reads TEXT,
    # so int(...) turns that text into a number we can compare.
    guess = int(input("Guess #" + str(guess_number) + ": "))

    # Compare the guess to the secret number.
    if guess == secret:
        print("Correct! You got it in", guess_number, "tries.")
        won = True
        break               # leave the loop early - the game is over
    elif guess < secret:
        print("Too low!")
    else:
        print("Too high!")


# ----- 5. After the loop: did we win? ------------------------
# If we never set "won" to True, the player ran out of guesses.
if not won:
    print()
    print("Out of guesses! The number was", secret, ".")

print()
print("Thanks for playing!")
