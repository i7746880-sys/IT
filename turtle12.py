#!/usr/bin/python3

import turtle

turtle.shape('turtle')
turtle.speed(0)

turtle.penup()
turtle.goto(-200, 0)
turtle.pendown()
turtle.setheading(90)

for _ in range(4):
    turtle.circle(-40, 180)  
    turtle.circle(-10, 180)  

turtle.done()

