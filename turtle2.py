#!/usr/bin/python3

import turtle

turtle.shape('turtle')
turtle.speed(0)

n = 100
for _ in range(n):
    turtle.forward(5)
    turtle.left(360 / n)

turtle.done()
