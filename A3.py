L = [4, 5, 1, 3, 6, 3, 2, 1, 7]
print("original list: ", L)
count = 0

for i in L:
    count += i

avg = count / len(L)
print("sum = ", count)
print("average = ", avg)


L.sort()
print("smallest element: ", L[0])
print("largest element: ", L[-1])