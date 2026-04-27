# s1 = "Python is fun"
# print(s1[0])
# print(s1[-1])
# print(len(s1))
#
# lang = "python"
# version = "3.14.3"
# print(lang+version)
# #print("python" - p"")#it give error because minus operator can't work with class
# print(s1 * 3)#it work because * is repetation oprater in string class

# Membership operation
# in: membership operators
# not in: reverse of in operator
#s1 = "python is fun"
# print("python" in s1)#it give true
# print("i" in s1)#it give also true
# print("z" in s1)#it give false

# not in
# print("python" not in s1)#it give false
# print("i" not in s1)#it give also false
# print("z" not in s1)#it give true

# comparison of string
# print("python" == "python")#it give true
# print("python " == "python")# it give false because in first string the space is used


# removing spaces from string by using function called strip written as .strip()
# s1 = "python   "
# s2 = s1.strip()
# print(s2)
#
# print(s1.strip() == "python")#it give true


# replace()
s1="we are learning python"
print(s1)
print(s1.replace("python","Java"))#it don't reasign the string in s1 variable
print(s1)
print(s1.replace("e","E"))#it replace all the small e that lying in s1 with capital E
print(s1.replace("e","E",1))#it replace only first e
print(s1.replace("e","E",2))#it replace only first 2e
