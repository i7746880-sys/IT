#!/usr/bin/python3
import turtle
import math

n = int(input())
r = 100

turtle.shape('turtle')
turtle.penup()
turtle.goto(0, -r)
turtle.pendown()
turtle.circle(r)

angle = 360 / n
side = 2 * r * math.sin(math.pi / n)

turtle.penup()
turtle.goto(r, 0)
turtle.setheading(90 + angle / 2)
turtle.pendown()

i = 0
while i < n:
    turtle.forward(side)
    turtle.left(angle)
    i += 1

turtle.mainloop()

