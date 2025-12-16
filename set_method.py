s1 = {1,4,55,5,5,8,55,"abhi"}
print(s1, type(s1))

s2 = {1,56,7,8,45,9,5}
s1.add(56)
print(s1)

print(len(s1))

print(s1.union(s2))
print(s1.intersection(s2))
