
s1= "Hello World"
print(s1)
"""
# length of the string
print(len(s1))

# Indexing
print("frist char",s1[0])
print("last char",s1[-1])
"""

"""
syntax of indexing: string[index]
Syntax of slicing: string[start:stop:step]
>> start: starting index at which the slicing operation starts
>> stop: ending index at which the slicing stops (excluded)
>> step: integer that specifies the step for the slicing 
"""
print(s1[2:7:1])
print(s1[2:9:2])
print(s1[1:12:3])