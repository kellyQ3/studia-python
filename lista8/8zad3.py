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


def zagadka(imie_nazwisko):
    nazwa = ''.join(c for c in imie_nazwisko.lower() if c.isalpha())
    litery_nazwy = licz_litery(nazwa)

    oryginal = set(
        ''.join(c for c in w if c.isalpha())
        for w in imie_nazwisko.lower().split()
    )

    kandydaci = set()
    with open('slowa.txt', encoding='utf-8') as plik:
        for linia in plik:
            slowo = linia.strip().lower()
            if slowo and len(slowo) < len(nazwa) and czy_ukladalne(litery_nazwy, slowo):
                kandydaci.add(slowo)
    kandydaci = sorted(kandydaci)

    pary = []
    for i in range(len(kandydaci)):
        for j in range(i + 1, len(kandydaci)):
            w1 = kandydaci[i]
            w2 = kandydaci[j]
            if len(w1) + len(w2) == len(nazwa):
                if licz_litery(w1 + w2) == litery_nazwy:
                    if {w1, w2} != oryginal:
                        pary.append((w1, w2))
    return pary


def pokaz(imie_nazwisko):
    pary = zagadka(imie_nazwisko)
    if not pary:
        print('Brak zagadek dla', imie_nazwisko)
    for w1, w2 in pary:
        print(w1, w2, '-', imie_nazwisko)


for osoba in ['Bolesław Prus', 'Fabian Lenart', 'Michał Gorzelańczyk','Filip Wądołowski','Patryk Czopur']:
    pokaz(osoba)