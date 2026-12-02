"""
@author: YuZhangWang
@date: 2022/6/23 23:09:22
@link: https://www.yuzhang.wang/
"""

import turtle as t


def GoTo(XValue, YValue):
    t.up()
    t.goto(XValue, YValue)
    t.down()


def Head(XValue, YValue, Radius):
    GoTo(XValue, YValue)
    t.speed(20)
    t.circle(Radius)
    Leg(XValue, YValue)


def Leg(XValue, YValue):
    t.right(90)
    t.forward(180)
    t.right(30)
    t.forward(100)
    t.left(120)
    GoTo(XValue, YValue - 180)
    t.forward(100)
    t.right(120)
    t.forward(100)
    t.left(120)
    Hand(XValue, YValue)


def Hand(XValue, YValue):
    GoTo(XValue, YValue - 60)
    t.forward(100)
    t.left(60)
    t.forward(100)
    GoTo(XValue, YValue - 90)
    t.right(60)
    t.forward(100)
    t.right(60)
    t.forward(100)
    t.left(60)
    Eye(XValue, YValue)


def Eye(XValue, YValue):
    GoTo(XValue - 50, YValue + 130)
    t.right(90)
    t.forward(50)
    GoTo(XValue + 40, YValue + 130)
    t.forward(50)
    t.left(90)


def BigCircle(Size):
    t.speed(20)
    for _IndexValue in range(150):
        t.forward(Size)
        t.right(0.3)


def Line(Size):
    t.speed(20)
    t.forward(51 * Size)


def SmallCircle(Size):
    t.speed(20)
    for _IndexValue in range(210):
        t.forward(Size)
        t.right(0.786)


def Heart(XValue, YValue, Size):
    GoTo(XValue, YValue)
    t.left(150)
    t.begin_fill()
    Line(Size)
    BigCircle(Size)
    SmallCircle(Size)
    t.left(120)
    SmallCircle(Size)
    BigCircle(Size)
    Line(Size)
    t.end_fill()


def Main():
    t.pensize(2)
    t.color("red", "pink")
    Head(-120, 100, 100)
    Heart(250, -80, 1)
    GoTo(100, -300)
    t.write("To: 智慧与美貌并存的", move=True, align="left", font=("楷体", 20, "normal"))
    t.done()


Main()
