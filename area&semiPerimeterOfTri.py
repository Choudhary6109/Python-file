"""
when all the side of tringle is known - a,b,c
semi perimeter (s) = (a+b+c)/2
area = square root of (s*(s-a)*(s-b)*(s-c))
"""
a=float(input("enter 1st side of tringle: "))
b=float(input("enter 2nt side of tringle: "))
c=float(input("enter 3rd side of tringle: "))
s= (a+b+c)/2
area = (s*(s-a)*(s-b)*(s-c)) ** 0.5
print(f"The area of the tringle is ",round(area,2))
print("semi perimeter of the tringle is ",round(s,2))