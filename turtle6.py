#!/usr/bin/python3

import turtle

turtle.shape('turtle')
n = 12  # количество лап
length = 100

for _ in range(n):
    turtle.forward(length)
    turtle.stamp()
    turtle.backward(length)
    turtle.left(360 / n)

turtle.done()
