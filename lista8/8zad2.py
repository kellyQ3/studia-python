def licz_litery(s):
    licznik = {}
    for litera in s:
        licznik[litera] = licznik.get(litera,0) +1
    return licznik

def czy_ukladalne(slowo,kandydat):
    litery_zrodlo = licz_litery(slowo)
    litery_kandydat = licz_litery(kandydat)

    for lit, ile in litery_kandydat.items():
        if litery_zrodlo.get(lit, 0) < ile:
            return False
        
    return True

slowa = ["aktyw","kot","motyl","żak","kotka"]
for x in range(len(slowa)):
    if czy_ukladalne('lokomotywa',slowa[x]):
        print("Z lokomotywa mozna ulozyc", slowa[x])
    else:
        print("Z lokomotywa nie mozna ulozyc", slowa[x])