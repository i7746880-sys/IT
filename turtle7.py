#!/usr/bin/python3

import turtle

turtle.shape('turtle')
turtle.speed(0)

for i in range(200):
    turtle.forward(i * 0.1)
    turtle.left(15)

turtle.done()
