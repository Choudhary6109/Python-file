#  slicing of list
# syntax: list[start index,end index,steps]

l1 = [1,6,5,7,89,3,4,2,67.9]
print(l1[1:6:1])

# concatination of lists/joining of lists
# operator: +
l2 = [1,4,7]
l3 = [2,8]
print(l2+l3)

# repetation of list
# operators: *
print(l2 * 3)

# append()
# this function add item at the end of list
# syntax: list.append(item)

fruits = ["apple", "banana", "cherry"]
print(fruits)
# print(fruits.append("orange"))#it give us none
# print(fruits.pop())
# print(fruits.pop())
fruits.append("orange")
print(fruits)

# remove()
# syntax: list.remove(item)
fruits.remove("orange")
print(fruits)


# insert()
# add an element before the specified index
# syntax: list.insert(index,item)

fruits.insert(1,"orange")
print(fruits)


