def llegir_llista():

    l = list()
    e = "a"

    while e != "":
        e = input("")

        if e != "":
            l.append(e)

    return l


def nums_que_comencen_per(llista, lletra):

    l = list()

    for e in llista:
        if e[:1] == lletra:
            l.append(e)

    return l


l = llegir_llista()
c = input("Intro el caràcter: ")
print(nums_que_comencen_per(l, c))