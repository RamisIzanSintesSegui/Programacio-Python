def num_majuscules(c):
    l = list()
    for e in c:
        if e == e.upper():
            l.append(e)
    return l

c = input()
print(num_majuscules(c))