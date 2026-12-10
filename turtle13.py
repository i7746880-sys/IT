#!/usr/bin/python3

import turtle

turtle.shape('turtle')
turtle.speed(0)

def filled_circle(x, y, radius, color):
    turtle.penup()
    turtle.goto(x, y - radius)
    turtle.setheading(0)
    turtle.pendown()
    turtle.fillcolor(color)
    turtle.begin_fill()
    turtle.circle(radius)
    turtle.end_fill()

filled_circle(0, 0, 100, 'yellow')

filled_circle(-35, 35, 15, 'blue')
filled_circle(35, 35, 15, 'blue')

turtle.penup()
turtle.goto(0, 15)
turtle.setheading(-90)
turtle.pensize(8)
turtle.pencolor('black')
turtle.pendown()
turtle.forward(30)

turtle.penup()
turtle.goto(-50, -25)
turtle.setheading(-90)
turtle.pencolor('red')
turtle.pendown()
turtle.circle(50, 180)

turtle.done()

