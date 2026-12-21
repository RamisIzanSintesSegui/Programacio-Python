def llegir_llista():

    l = list()
    e = "a"

    while e != "":
        e = input("")

        if e != "":
            l.append(int(e))

    return l


def mostrar_majors_que(t, num):

    l = list()

    for e in t:
        if e > num:
            l.append(e)

    print(l)


t = tuple(llegir_llista())
n = int(input("Número a comparar: "))
mostrar_majors_que(t, n)