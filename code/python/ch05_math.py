# ============================================================
#  Chapter 5 - Numbers & Maths
#  Run me with:   py ch05_math.py
# ============================================================
#
#  Lines that start with a "#" are COMMENTS.
#  Python ignores them - they are notes for humans (you!).
#  This file does NOT ask any questions, so it just runs straight
#  through from top to bottom. Read each comment, then the code below it.


# ----- 1. The four everyday operators -----------------------
# Add, subtract, multiply (star *), and divide (slash /).
print("5 + 3  =", 5 + 3)
print("10 - 4 =", 10 - 4)
print("6 * 7  =", 6 * 7)        # * is multiply, NOT the letter x
print("20 / 4 =", 20 / 4)


# ----- 2. Divide / always gives a float (a decimal) ---------
# Even when it divides perfectly, you get a .0 on the end.
print("7 / 2  =", 7 / 2)        # 3.5
print("20 / 4 =", 20 / 4)       # 5.0  <- note the .0


# ----- 3. Whole-part division // and remainder % ------------
# Share 17 sweets among 5 friends:
print("17 // 5 =", 17 // 5)     # 3  -> each friend gets 3 sweets
print("17 % 5  =", 17 % 5)      # 2  -> 2 sweets are left over


# ----- 4. Even or odd, using % 2 ----------------------------
# If a number % 2 is 0 it is even; if it is 1 it is odd.
number = 13                     # change this number and run again!
remainder = number % 2
print("Testing the number", number)
print("number % 2 =", remainder)

# We can even let Python decide the word for us:
if remainder == 0:
    print(number, "is EVEN")
else:
    print(number, "is ODD")


# ----- 5. Powers with ** ------------------------------------
# Two stars ** means "to the power of".
print("2 ** 3  =", 2 ** 3)      # 8   (2 * 2 * 2)
print("5 ** 2  =", 5 ** 2)      # 25  (5 squared)
print("10 ** 3 =", 10 ** 3)     # 1000


# ----- 6. Order of operations (BODMAS) ----------------------
# * and / happen before + and -. Brackets ( ) go first of all.
print("2 + 3 * 4   =", 2 + 3 * 4)     # 14, because 3*4 is done first
print("(2 + 3) * 4 =", (2 + 3) * 4)   # 20, because brackets win


# ----- 7. round() and abs() ---------------------------------
# round(x, 2) keeps 2 decimal places. abs(x) removes the minus sign.
print("round(3.14159, 2) =", round(3.14159, 2))   # 3.14
print("round(7 / 3, 2)   =", round(7 / 3, 2))     # 2.33
print("abs(-9) =", abs(-9))     # 9
print("abs(9)  =", abs(9))      # 9


# ----- 8. Maths with variables ------------------------------
length = 8
width = 5
area = length * width
print("A rectangle", length, "by", width, "has area", area)


# ----- Your turn! -------------------------------------------
# Change the value of "number" near the top and run the file again
# to test a different number for even or odd.
# You can also add your own sum below, for example:
# print("My sum:", 100 // 7, "remainder", 100 % 7)
