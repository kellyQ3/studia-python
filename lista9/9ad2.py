def licz_litery(s):
    licznik = {}
    for litera in s:
        licznik[litera] = licznik.get(litera, 0) + 1
    return licznik


def czy_ukladalne(litery_zrodlo, kandydat):
    litery_kandydat = licz_litery(kandydat)
    for lit, ile in litery_kandydat.items():
        if litery_zrodlo.get(lit, 0) < ile:
            return False
    return True

#
def odejmij(licznik, slowo):
    kopia = dict(licznik)
    for lit in slowo:
        if kopia.get(lit, 0) == 0:
            return None
        kopia[lit] -= 1
    return kopia

def klucz_z_licznika(licznik):
    return ''.join(sorted(''.join(lit * ile for lit, ile in licznik.items())))
#

def zagadka(imie_nazwisko):
    nazwa = ''.join(c for c in imie_nazwisko.lower() if c.isalpha())
    litery_nazwy = licz_litery(nazwa)

    wszystkie = set()
    with open('slowa.txt', encoding='utf-8') as plik:
        for linia in plik:
            slowo = linia.strip().lower()
            if slowo:
                wszystkie.add(slowo)

    slownik = {}
    for slowo in wszystkie:
        slownik.setdefault(''.join(sorted(slowo)), []).append(slowo)

    kandydaci = sorted(
        s for s in wszystkie
        if len(s) < len(nazwa) and czy_ukladalne(litery_nazwy, s)
    )

    wyniki = set()
    for i in range(len(kandydaci)):
        w1 = kandydaci[i]
        reszta1 = odejmij(litery_nazwy, w1)
        for j in range(i, len(kandydaci)):
            w2 = kandydaci[j]
            reszta2 = odejmij(reszta1, w2)
            if reszta2 is None:
                continue
            klucz = klucz_z_licznika(reszta2)
            if not klucz:         
                continue
            for w3 in slownik.get(klucz, []):
                wyniki.add(tuple(sorted((w1, w2, w3))))
    return sorted(wyniki)


def pokaz(imie_nazwisko):
    trojki = zagadka(imie_nazwisko)
    if not trojki:
        print('Brak zagadek dla', imie_nazwisko)
    for w1, w2, w3 in trojki:
        print(w1, w2, w3, '-', imie_nazwisko)


for osoba in ['Bolesław Prus', 'Fabian Lenart']:
    pokaz(osoba)