#!/usr/bin/python3

import turtle
import math

turtle.shape('turtle')
turtle.speed(0)

def draw_polygon(n, radius):
    angle = 360 / n
    side = 2 * radius * math.sin(math.pi / n)
    turtle.penup()
    turtle.goto(radius, 0)
    turtle.setheading(90 + angle / 2)
    turtle.pendown()
    for _ in range(n):
        turtle.forward(side)
        turtle.left(angle)

for n in range(3, 13):  
    draw_polygon(n, (n - 2) * 15)

turtle.done()

