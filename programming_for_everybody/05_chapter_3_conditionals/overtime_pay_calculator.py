"""
Assignment: Overtime Pay Calculator

Write a program to prompt the user for hours and rate per hour using input to compute gross pay.
Pay the hourly rate for the hours up to 40 and 1.5 times the hourly rate for all hours worked above 40 hours.
The hours and rate are in the Input area (the pay should be 498.75).
"""

hrs = input("Enter Hours:")
rate = input("Enter Rate:")

h = float(hrs)
r = float(rate)

if h <= 40 :
    pay = h*r
else :
    pay = 40 *r + (h-40)*r*1.5

print(pay)