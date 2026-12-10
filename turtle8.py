#!/usr/bin/python3

import turtle

turtle.shape('turtle')
turtle.speed(0)

for i in range(1, 40):
    turtle.forward(i * 5)
    turtle.left(90)

turtle.done()

