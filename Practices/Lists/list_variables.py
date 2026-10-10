a = [1,2,3]
b = a
# a = [4,5,6,7,8,"aa"]
# print("changed complete list")
# print(a, b)
# a[0] = 11
# print(a, b)

b = a.copy()
a[0]=11
print(a,b)