"""
amount = p(1+r/100)**t
p: principal
r: rate
t: tim
compound interest = amount - principal
"""
principal = float(input("enter principal: "))
rate = float(input("enter rate: "))
time = float(input("enter time: "))
#amount = principal*(1+rate/100) ** time
amount2 = principal*pow((1+rate/100), time)
print(round(amount2,2))
ci = amount2 - principal
print("compound interest",round(ci,2))