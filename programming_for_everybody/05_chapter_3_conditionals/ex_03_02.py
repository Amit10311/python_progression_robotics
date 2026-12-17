"""
    Exercise 2: Rewrite your pay program using try and except
    so that your program handles non-numeric input gracefully by printing a message and exiting the program.
"""

hrs = input("Enter Hours:")
rate = input("Enter Rate:")

try:
    fh = float(hrs)
    fr = float(rate)
except:
    print("Error, please enter numeric input")
    exit()

print(fh, fr)
if fh > 40 :
    reg = fh * fr
    otp = (fh - 40.0) * fr *0.5
    pay = reg + otp
else :
    pay = fh * fr
print("Pay :", pay)