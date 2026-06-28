# ============================================================
#  Chapter 12 - Mini Projects: Quiz Game
#  Run me with:   py proj_quiz.py
# ============================================================
#
#  Example inputs (type one answer per line when it asks):
#     printf "delhi\n4\nblue\npython\n" | py proj_quiz.py
#
#  How the quiz works:
#   - We keep a LIST of questions, each paired with its answer.
#   - We ask each question one by one and read the player's answer.
#   - We add 1 to the score for every correct answer.
#   - At the end we print the final score out of the total.
#  There is a fixed number of questions, so the quiz ALWAYS ends.


# ----- 1. The questions and their answers --------------------
# Each item in the list is a small list: [question, correct answer].
# Keeping them together makes it easy to loop over them.
questions = [
    ["What is the capital of India? ", "delhi"],
    ["What is 2 + 2? ", "4"],
    ["What colour is the sky on a clear day? ", "blue"],
    ["Which programming language are we learning? ", "python"],
]


# ----- 2. Start the score at zero ----------------------------
score = 0
total = len(questions)      # len() tells us HOW MANY questions there are

print("-----------------------------------")
print("   QUIZ TIME!")
print("-----------------------------------")
print("Answer", total, "questions. Type your answer and press Enter.")
print()


# ----- 3. Ask every question in the list ---------------------
# "item" becomes one [question, answer] pair each time around.
for item in questions:
    question_text = item[0]     # the part before the comma
    correct_answer = item[1]    # the part after the comma

    # Ask the question and read what the player types.
    reply = input(question_text)

    # .strip() removes extra spaces, .lower() makes it all small letters,
    # so "Delhi", "delhi " and "DELHI" all count as correct.
    if reply.strip().lower() == correct_answer:
        print("Correct!")
        score = score + 1       # one more point
    else:
        print("Oops. The answer was:", correct_answer)
    print()


# ----- 4. Show the final score -------------------------------
print("-----------------------------------")
print("You scored", score, "out of", total)

# A friendly message that depends on the score.
if score == total:
    print("Perfect! Well done!")
elif score >= total / 2:
    print("Good job - keep practising!")
else:
    print("Nice try - have another go!")
