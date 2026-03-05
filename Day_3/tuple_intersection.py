tuple1 = (1,2,3,4)
tuple2 = (1,5,6,4)
lst=[]
for t in tuple1:
    if t in tuple2:
        lst.append(t)
print(tuple(lst))