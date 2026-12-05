import random
from collections import defaultdict as dd

pol_ang = dd(lambda:[])

#
licznik = dd(int)

for linia in open('brown.txt'):
    for slowo in linia.split():
        slowo = slowo.lower().strip('.,;:!?"()')
        licznik[slowo] += 1
#

for x in open('pol_ang.txt'):
    x = x.strip()
    L = x.split('=')
    if len(L) != 2:
        continue    
    pol, ang = L
    pol_ang[pol].append(ang)

#
def najczestsze(zbior):
    maks = licznik[zbior[0]]
    najlepsze = [zbior[0]]
    for slowa in range(1,len(zbior)):
        if licznik[zbior[slowa]] > maks:  
            maks = licznik[zbior[slowa]] 
            najlepsze = [zbior[slowa]]
        elif licznik[zbior[slowa]] == maks:
            najlepsze.append(zbior[slowa])

    losowe = random.randint(0,len(najlepsze)-1)       
    return najlepsze[losowe]
#

def tlumacz(polskie):
    wynik = []
    for s in polskie:
        if s in pol_ang:
            najlepsze =  najczestsze(pol_ang[s])
            wynik.append(najlepsze)
        else:
            wynik.append('[?]')
    return ' '.join(wynik)
        
zdanie = 'chłopiec z dziewczyna pójść do kino'.split()
for x in range(5):
    print (tlumacz(zdanie))            
            
