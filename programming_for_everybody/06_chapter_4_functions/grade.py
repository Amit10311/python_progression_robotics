"""
Exercise 3: Write a program to prompt for a score between 0.0 and 1.0.
If the score is out of range, print an error message.
If the score is between 0.0 and 1.0, print a grade using the following table:
"""


def grade_fun(x):
    # Guard against scores outside the expected 0.0-1.0 range.
    if x < 0.0 or x > 1.0:
        return "Bad score"

    # Convert numeric score bands to letter grades.
    if x >= 0.9:
        return "A"
    elif x >= 0.8:
        return "B"
    elif x >= 0.7:
        return "C"
    elif x >= 0.6:
        return "D"
    else:
        return "F"


score = input("Enter your score: ")

try:
    score = float(score)
    print(score)
    result = score / 0
except ValueError:
# except:
    # Handle non-numeric input.
    print("Bad score")
    exit()

grade = grade_fun(score)
