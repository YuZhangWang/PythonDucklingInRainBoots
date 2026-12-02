"""
@author: YuZhangWang
@date: 2022/6/23 22:53:47
@link: https://www.yuzhang.wang/
"""

# !/usr/bin/env python
import turtle

Aj = turtle.Pen()
YValue = 0
Aj.speed(5)
# turtle.screensize(200,800)
turtle.bgcolor("black")


# aj.shape("turtle")
def Head():
    Aj.color("green")
    Aj.fd(160)
    XValue = Aj.xcor()
    Aj.seth(90)
    Aj.begin_fill()
    # aj.color("green")
    Aj.circle(XValue / 2, 180)
    Aj.end_fill()
    Aj.penup()
    Aj.goto(33, 37)
    Aj.pendown()
    Aj.dot(13, "black")
    Aj.penup()
    Aj.goto(126, 37)
    Aj.pendown()
    Aj.dot(13, "black")
    Aj.penup()
    Aj.home()
    Aj.pendown()
    Aj.hideturtle()
    Aj.fd(160)
    Aj.seth(90)
    Aj.circle(XValue / 2, 60)
    Aj.right(90)
    Aj.pensize(5)
    Aj.fd(30)

    Aj.penup()
    Aj.home()
    # aj.pendown()
    Aj.hideturtle()
    Aj.fd(160)
    Aj.seth(90)
    Aj.circle(XValue / 2, 120)
    Aj.right(90)
    Aj.pensize(5)
    Aj.pendown()
    Aj.fd(30)
    Aj.penup()
    Aj.home()
    Aj.penup()


def Body():
    Aj.pensize(0)

    Aj.home()
    Aj.showturtle()
    Aj.goto(0, -7)
    Aj.pendown()
    Aj.begin_fill()
    Aj.fd(160)
    Aj.right(90)
    Aj.fd(120)
    Aj.right(90)
    Aj.fd(160)
    Aj.right(90)
    Aj.fd(120)
    Aj.end_fill()


def Legs():
    Aj.penup()
    # turtle.color("red")
    Aj.goto(33, -169)
    Aj.pendown()
    Aj.pensize(32)
    Aj.fd(43)
    Aj.penup()
    Aj.goto(130, -169)
    Aj.pendown()
    Aj.fd(43)
    Aj.penup()


def Hands():
    Aj.home()
    Aj.pensize(30)
    Aj.goto(-18, -77)
    Aj.pendown()
    Aj.left(90)
    Aj.fd(65)
    Aj.penup()
    Aj.goto(179, -77)
    Aj.pendown()
    Aj.fd(65)
    Aj.penup()
    Aj.fd(100)
    Aj.hideturtle()
    Aj.circle(100)
    Aj.circle(100, 360, 59)
    Aj.reset()
    turtle.bgcolor("black")
    turtle.pencolor("green")
    turtle.hideturtle()
    turtle.goto(-300, 0)
    Aj.hideturtle()
    turtle.write("Thank you for watching....", font=("Bodoni MT Black", 28, "bold"))
    turtle.penup()
    turtle.goto(-40, -170)
    turtle.pendown()
    turtle.pencolor("yellow")
    turtle.write("Developed by 一个超会写Bug的安太狼", font=("Palatino Linotype", 22, "bold"))


Head()
Body()
Legs()
Hands()
turtle.done()
