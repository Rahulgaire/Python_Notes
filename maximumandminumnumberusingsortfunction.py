tup=(5,20,3,7,6,8)
k=2
max_ele=[]
min_ele=[]
for elem in tup:
    max_ele.append(elem)
    max_ele.sort(reverse=True)
    if len(max_ele)>k:
        max_ele.pop()
    min_ele.append(elem)
    min_ele.sort()
    if len(min_ele)>k:
        min_ele.pop()
print("Maximum ",k," element are ",max_ele)
print("Minimum ",k," element are ",min_ele)
