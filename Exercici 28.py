def llegir_llista():

    l=list()
    e="a"
    while e!="":
        e = input("")
        if e!="":
            l.append(e)
    return l
def filtrar_paraules(llista, longitud):
    l = list()
    for e in llista:
        if len(e) > longitud:
            l.append(e)
    return l


llistap = llegir_llista()
longitud = int(input("Introdueix la longitud que volsd cercar: "))
print(filtrar_paraules(llistap, longitud))