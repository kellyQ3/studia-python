lista_slowa = []
with open  ('slowa.txt', encoding='utf-8') as plik:
    for linia in plik:
        slowo = linia.strip()
    if slowo:
        lista_slowa.append(slowo)

def sy_la_by(slowo):
    samogloski = "aeiouy"
    wynik = []
    sylaba = ""
    for litera in slowo:
        sylaba += litera
        if litera in samogloski:
            wynik.append(sylaba)
            sylaba = ""
    if sylaba:
        if wynik:
            wynik[-1] += sylaba
        else:
            wynik.append(sylaba)
    return wynik

def wyszukaj_rym(slowo, liczba_sylab):
    slowa_wynik = []
    koncowka = sy_la_by(slowo)[-liczba_sylab:]
    for slowo_z_pliku in lista_slowa:
        sylaby = sy_la_by(slowo_z_pliku)
        if (len(sylaby) >= liczba_sylab
                and sylaby[-liczba_sylab:] == koncowka
                and slowo_z_pliku != slowo):
            slowa_wynik.append(slowo_z_pliku)
    return slowa_wynik

print(wyszukaj_rym('siostrzenica',2))