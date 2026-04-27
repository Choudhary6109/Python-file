"""
extend()
remove()
pop()
popleft()
popleft()
"""
# extend it is similar to append() but it add more then one element at the last of the list

l1 = ["apple", "banana", "cherry"]
print(l1)
l1.extend(["grapes", "banana", "cherry"])
print(l1)

#remove delete element using value
l2 = [1,2,3,4,5,6]
print(l2)
l2.remove(5)
print(l2)

#pop delete element using index
l3 = [10,20,30,40,50]
print(l3)
l3.pop(2)
print(l3)
l3.pop(-1)
print(l3)
print(l3)