#!/usr/bin/python3

import turtle

turtle.shape('turtle')
turtle.speed(0)

for i in range(10):
    side = 20 + i * 20
    turtle.penup()
    turtle.goto(-side / 2, -side / 2)
    turtle.pendown()
    for _ in range(4):
        turtle.forward(side)
        turtle.left(90)

turtle.done()

