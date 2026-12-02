"""
@author: YuZhangWang
@date: 2022/6/23 22:59:39
@link: https://www.yuzhang.wang/
"""

# -*- coding: utf-8 -*-

import random
from turtle import (
    color,
    colormode,
    down,
    forward,
    goto,
    ht,
    left,
    right,
    setup,
    speed,
    up,
)

Length = 2
Angle = 90
setup(1280, 720)
up()
goto(-600, -350)
down()


def DrawPath(Path):
    for Symbol in Path:
        if Symbol == "F":
            colormode(255)
            color(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            forward(Length)
        elif Symbol == "-":
            right(Angle)
        elif Symbol == "+":
            left(Angle)
    ht()


def ApplyRule(Path):
    Rule = "F+F-F-F+F"
    return Path.replace("F", Rule)


Path = "F"
speed(0)
for _Index in range(5):
    Path = ApplyRule(Path)
for _Index in range(5):
    DrawPath(Path)
up()
goto(-478, -228)
down()
for _Index in range(4):
    DrawPath(Path)
up()
goto(-356, -106)
down()
for _Index in range(3):
    DrawPath(Path)
up()
goto(-235, 16)
down()
for _Index in range(2):
    DrawPath(Path)
up()
goto(-115, 137)
down()
DrawPath(Path)
