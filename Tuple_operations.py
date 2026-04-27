"""
Operations on tuples
concatenation, repetition, membership
count, index
min, max, sum
"""

# concatenation
student_details1 = (1001, "abdul")
student_details2 = (78.5, 91.0, 60.5, 97.9)

# +
student_details = student_details1 + student_details2
print(student_details)

# repetition *
t1 = ("class 5", 5000)
print(t1 * 3)

# membership IN & NOT IN
print(91.0 in student_details)
print(91.0 not in student_details)

# count()
# tuple.count(element)
print(student_details.count(91.0))


# Index() return the index of element
# tuple.index(element)
print(student_details.index(91.0))
print(student_details.index("abdul"))
# print(student_details.index(40)) # it give us error

# min(tuple)
# max(tuple)
# sum(tuple)
t2 = (1,2,3,4,5,6,7,8,9,10)
print(f"Smallest number is {min(t2)}")
print(f"largest number is {max(t2)}")
print(f"sum  of element of tuple {sum(t2)}")


