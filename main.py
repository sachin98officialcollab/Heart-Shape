import turtle
import math
import time

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Heartbeat Heart")

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.width(2)

def heart_x(k):
    return 15 * math.sin(k) ** 3

def heart_y(k):
    return (
        12 * math.cos(k)
        - 5 * math.cos(2 * k)
        - 2 * math.cos(3 * k)
        - math.cos(4 * k)
    )

def draw_heart(scale, color):
    t.clear()
    t.color(color)
    t.penup()
    first = True

    for i in range(0, 6000):
        k = i / 100
        x = heart_x(k) * scale
        y = heart_y(k) * scale

        if first:
            t.goto(x, y)
            t.pendown()
            first = False
        else:
            t.goto(x, y)

colors = ["red", "hot pink", "deep pink", "crimson"]

while True:
    for c in colors:
        draw_heart(20, c)   
        time.sleep(0.15)

        draw_heart(22, c)  
        time.sleep(0.15)
