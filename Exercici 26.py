def llegir_llista():

    l=list()
    e="a"
    while e!="":
        e = input("")
        if e!="":
            l.append(int(e))
    return l
def gran_llista(l):

    l.sort()
    return l[-1:]

l = llegir_llista()
print("{}".format(gran_llista(l)))