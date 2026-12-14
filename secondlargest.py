a=[3,7,8,12,34,2]
result=[]
largest = smallest = 0
for n in a:
    if n>largest:
        result.append(n)
print (result)     
m=max(a)
v=a.index(m)
a.pop(v)
print("second largest", max(a))
