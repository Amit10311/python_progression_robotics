"""
Enter Hours:45
Enter rate:10.5
Pay 498.75
"""


def computepay(h, r):
    if h > 40:
        reg = h * r
        otp = (h - 40) * r * 0.5
        return reg + otp
    return h * r


hrs = input("Enter Hours:")
rate = input("Enter rate:")

hrs = float(hrs)
rate = float(rate)

p = computepay(hrs, rate)
print("Pay", p)
