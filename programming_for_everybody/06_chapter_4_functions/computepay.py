"""
Enter Hours:45
Enter rate:10.5
Pay 498.75
"""


def computepay(h, r):
    if h > 40:
        reg = h * r
        otp = (h - 40) * r * 0.5
        pay = reg + otp
    else:
        pay = h * r
    return pay


hrs = input("Enter Hours:")
rate = input("Enter rate:")
try:
    hrs = float(hrs)
    rate = float(rate)
except:
    print("Error, please enter numeric input")
    exit()

p = computepay(hrs, rate)
print("Pay", p)
