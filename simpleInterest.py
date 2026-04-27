"""
Simple Interest = p*r*t/100
p: principal amount
r: rate of interest
t: time duration
"""

principal = float(input("enter principal amount: "))
rate = float(input("enter rate of interest: "))
time = float(input("enter time duration: "))
si = (principal*rate*time)/100
print("simple interest: ",si)