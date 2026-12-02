"""
@author: YuZhangWang
@date: 2022/6/23 22:58:21
@link: https://www.yuzhang.wang/
"""

# -*- coding: utf-8 -*-

import random
from turtle import (
    color,
    colormode,
    done,
    down,
    fd,
    goto,
    lt,
    rt,
    setup,
    speed,
    up,
)

Length = 10
Angle = 90
setup(1280, 720)
up()

goto(-640, -360)
down()


def DrawPath(Path):
    for Symbol in Path:
        if Symbol == "f":
            colormode(255)
            color(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            fd(Length)
        elif Symbol == "+":
            lt(Angle)
        elif Symbol == "-":
            rt(Angle)


def ApplyPath(Rules, Path):
    Lit = [XValue for XValue in Path]
    for Index in range(len(Lit)):
        Symbol = Lit[Index]
        if Symbol == "x" or Symbol == "y":
            Lit[Index] = Rules[Symbol]
    Path = "".join(Lit)
    return Path


Rules = {"x": "+yf-xfx-fy+", "y": "-xf+yfy+fx-"}
Path = "x"
speed(0)
for _Index in range(7):
    Path = ApplyPath(Rules, Path)
DrawPath(Path)
done()
