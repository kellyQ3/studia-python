from turtle import *

import random

def kwadrat(bok):
    begin_fill()
    for i in range(4):
      fd(bok)
      rt(90)
    end_fill()
    
def murek(s,bok):
  for a in s:
    if a == '1':
            color('black', 'yellow')
    elif a == '2':
            color('black', 'green')        
    elif a == '3':
            color('black', 'red')
    elif a == '4':
                color('black', 'purple')        
    elif a == '5':
                color('black', 'blue')       
    elif a == 'f':
         kwadrat(bok)
         fd(bok)
    elif a == 'b':
         kwadrat(bok)
         fd(bok)         
    elif a == 'l':
         bk(bok)
         lt(90)
    elif a == 'r':
        rt(90)
        fd(bok)
ht()
tracer(0,0) # szybkie rysowanie     
#murek('1f2fff1fff3ffrfffff2ffffflffff1fffffrfff1ffl',10)    
#murek('ff', 14)    


def kwadrat2(bok):
    kolor = random.randint(1,5)
    wynik = ''
    wynik += f'{kolor}'
    wynik += 'f' * bok
    rząd = 1
    while rząd < bok:
        kolor = random.randint(1,5)
        wynik += f"{kolor}lfl" 
        wynik += "f"*(bok-1)
        rząd += 1
        if rząd >= bok:
             break
        kolor = random.randint(1,5)
        wynik += f"{kolor}rfr" 
        wynik += "f"*(bok-1)
        rząd += 1
    return wynik



murek(kwadrat2(19), 14)   


penup()
goto(-300,0)
pendown()

def spirala(bok):
  wynik = ""
  cykl = "12345"
  i = 0
  while bok > 0:
    kolor = cykl[i % len(cykl)]
    wynik += f"{kolor}{'f' * bok}l"
    i += 1
    bok -= 1
  return wynik

murek(spirala(19),10)

update()
input()
