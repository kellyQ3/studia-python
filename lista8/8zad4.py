import random
import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

kolory = ['green', (0.5, 1, 0), 'yellow', 'orange', 'red', (0.5, 0, 0)]
turtle.tracer(0)
turtle.colormode(1.0)


def kwadrat(bok, kolor):
    t.fillcolor(kolor)
    t.begin_fill()
    for _ in range(4):
        t.forward(bok)
        t.right(90)
    t.end_fill()


def srednia_wazona(teren, wiersz, kolumna, granica, waga_srodka=2.0):
    suma_wazona = 0.0
    suma_wag = 0.0
    for wd in (-1, 0, 1):
        for kd in (-1, 0, 1):
            sasiad_wiersz = wiersz + wd
            sasiad_kolumna = kolumna + kd
            if 0 <= sasiad_wiersz < granica and 0 <= sasiad_kolumna < granica:
                waga = waga_srodka if (wd == 0 and kd == 0) else 1.0
                suma_wazona += teren[sasiad_wiersz][sasiad_kolumna] * waga
                suma_wag += waga
    return suma_wazona / suma_wag


def mapa(rozmiar_siatki, ile_wzgorz, kroki_wygladzania, rozmiar_kwadratu):
    # a)
    teren = [[0.0 for _ in range(rozmiar_siatki)] for _ in range(rozmiar_siatki)]

    # b) 
    for _ in range(ile_wzgorz):
        wiersz = random.randint(0, rozmiar_siatki - 1)
        kol = random.randint(0, rozmiar_siatki - 1)
        teren[wiersz][kol] = float(random.randint(20, 50))

    # c) 
    for _ in range(kroki_wygladzania):
        kopia = [wiersz[:] for wiersz in teren]
        for w in range(rozmiar_siatki):
            for k in range(rozmiar_siatki):
                kopia[w][k] = srednia_wazona(teren, w, k, rozmiar_siatki, 3.0)
        teren = kopia

    # d) 
    min_wart = teren[0][0]
    max_wart = teren[0][0]
    for wiersz in teren:
        for h in wiersz:
            if h < min_wart:
                min_wart = h
            if h > max_wart:
                max_wart = h

    start_x = -(rozmiar_siatki * rozmiar_kwadratu) / 2
    start_y = -(rozmiar_siatki * rozmiar_kwadratu) / 2

    t.penup()
    for idY in range(rozmiar_siatki):
        for idX in range(rozmiar_siatki):
            t.goto(start_x + idY * rozmiar_kwadratu, start_y + idX * rozmiar_kwadratu)
            h = teren[idX][idY]
            if max_wart > min_wart:
                znormalizowana = (h - min_wart) / (max_wart - min_wart)
            else:
                znormalizowana = 0.0


            podbita = znormalizowana ** 0.58
            kolorID = min(len(kolory) - 1, int(podbita * len(kolory)))
            kwadrat(rozmiar_kwadratu, kolory[kolorID])


mapa(100, 20, 100, 5)

turtle.update()
turtle.done()