def llegir_llista():

    l=list()
    e="a"
    while e!="":
        e = input("")
        if e!="":
            l.append(int(e))
    return l
def paraula_mes_llarga(l):
    llarga = ""
    for e in l:
        if len(e) > len(llarga):
            llarga = e
    return llarga

l = llegir_llista()
print("{}".format(paraula_mes_llarga(l)))