import turtle
t = turtle.Turtle()


def trojkat(bok,glebokosc):
    if glebokosc == 0:
        for _ in range(3):
            t.forward(bok)
            t.left(120)
    else:
        trojkat(bok / 2, glebokosc - 1)

        t.forward(bok / 2)
        trojkat(bok / 2, glebokosc - 1)

        t.backward(bok / 2)
        t.left(60)
        t.forward(bok / 2)
        t.right(60)
        trojkat(bok / 2, glebokosc - 1)

        t.left(60)
        t.backward(bok / 2)
        t.right(60)  
        

ekran = turtle.Screen()
ekran.tracer(0)
#t.speed(0)
t.hideturtle()  

trojkat(300, 4)

ekran.update()  
ekran.mainloop()