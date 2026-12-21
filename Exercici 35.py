def comptar_vocals(c):

    l = list()

    for i in range(5):
        l.append(0)

    for e in c:
        if e == 'a':
            l[0] = l[0] + 1
        elif e == 'e':
            l[1] = l[1] + 1
        elif e == 'i':
            l[2] = l[2] + 1
        elif e == 'o':
            l[3] = l[3] + 1
        elif e == 'u':
            l[4] = l[4] + 1
        else:
            print("")

    print("Hi ha {}-a, {}-e, {}-i, {}-o, {}-u".format(l[0], l[1], l[2], l[3], l[4]))


c = input("Intro una paraula: ")
comptar_vocals(c)