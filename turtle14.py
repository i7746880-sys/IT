#!/usr/bin/python3

import turtle

turtle.shape('turtle')
turtle.speed(0)

def draw_star(n, size):
    angle = 180 - (180 / n)
    for _ in range(n):
        turtle.forward(size)
        turtle.left(angle)

# Звезда с 5 вершинами
turtle.penup()
turtle.goto(-150, 0)
turtle.pendown()
draw_star(5, 120)

# Звезда с 11 вершинами
turtle.penup()
turtle.goto(50, 0)
turtle.pendown()
draw_star(11, 120)

turtle.done()

