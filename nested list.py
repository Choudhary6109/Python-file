# list inside the list

l1 = [5, 1.5, "pyrhon", True, None, [1,2,3],10]
# print(len(l1))

print(l1[-2][0])

l2 = [[1,2],[5,6],[3,4,[0,7]]]
print(len(l2))
print(l2[-1][-1][-1])# fetching 7 from this