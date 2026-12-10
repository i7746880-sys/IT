#!/usr/bin/python3

import turtle

turtle.shape('turtle')
turtle.speed(0)

def draw_circle(radius):
    turtle.circle(radius)

petals = 6
for _ in range(petals):
    draw_circle(50)
    turtle.left(360 / petals)

turtle.done()

