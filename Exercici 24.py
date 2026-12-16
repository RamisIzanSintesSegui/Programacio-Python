def llegir_llista():
    l = list()
    e = "a"
    while e != "":
        e = input("")
        if e != "":
            l.append(int(e))
    return l

def crear_punts(l):
    for e in l:
        print("{}".format("."*e))

l = llegir_llista()
crear_punts(l)