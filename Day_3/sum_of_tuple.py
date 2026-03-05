t1 = (1, 2, 3, 4)
t2 = (3, 5, 2, 1)
t3 = (2, 2, 3, 1)

zipped = zip(t1, t2, t3)


a, b, c, d = zipped
print(f'{a}, {b}, {c}, {d}')

def total(t):
    sum1 = 0
    for n in t:
        sum1 += n
    return sum1
l = []
l.append(total(a))
l.append(total(b))
l.append(total(c))
l.append(total(d))

sum_t = tuple(l)
print(sum_t)
# print(zipped)


zipped = tuple([a+b+c for a,b,c in zip(t1,t2,t3)])
print(zipped)

zipped = tuple(sum(item) for item in zip(t1,t2,t3))
print(zipped)