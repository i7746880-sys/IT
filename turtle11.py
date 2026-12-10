#!/usr/bin/python3

import turtle

turtle.shape('turtle')
turtle.speed(0)
turtle.setheading(90)  # направляем черепашку вверх

for i in range(1, 10):
    radius = 20 + i * 5
    turtle.circle(radius)
    turtle.circle(-radius)

turtle.done()

