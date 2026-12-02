"""
@author: YuZhangWang
@date: 2022/6/23 22:55:54
@link: https://www.yuzhang.wang/
"""

import random
import turtle as t
from turtle import (
    bgcolor,
    color,
    down,
    forward,
    goto,
    left,
    pos,
    right,
    setup,
    speed,
    up,
)


def DrawPath(Path):
    t.colormode(255)
    t.color(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
    for Symbol in Path:
        if Symbol == "F":
            forward(Length)
        elif Symbol == "-":
            right(Angle)
        elif Symbol == "+":
            left(Angle)


def ApplyRule(Path):
    Rule = "F+F--F+F"
    return Path.replace("F", Rule)


Length = 0.5
Angle = 60
setup(1280, 720)
bgcolor("black")
up()
color("#0fe6ca")
goto(0, 0)
down()
Path = "F--F--F"
speed(0)
up()
goto(-440, -250)
down()
for _IndexValue in range(5):
    Path = ApplyRule(Path)
DrawPath(Path)
DrawPath(Path)
DrawPath(Path)
FirstValue, SecondValue = pos()
for _IndexValue in range(3):
    up()
    FirstValue += 250
    goto(FirstValue, SecondValue)
    down()
    DrawPath(Path)
    DrawPath(Path)
    DrawPath(Path)
SecondValue += 220
for _IndexValue in range(2):
    up()
    FirstValue -= 250
    goto(FirstValue, SecondValue)
    down()
    DrawPath(Path)
    DrawPath(Path)
    DrawPath(Path)
SecondValue += 220
for _IndexValue in range(2):
    DrawPath(Path)
    DrawPath(Path)
    DrawPath(Path)
    up()
    FirstValue += 130
    goto(FirstValue, SecondValue)
    down()
