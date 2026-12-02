"""
@author: YuZhangWang
@date: 2022/6/23 22:54:30
@link: https://www.yuzhang.wang/
"""

# -*- coding: utf-8 -*-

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

Length = 5
Angle = 90
setup(1280, 720)
up()
goto(300, -100)

down()


def DrawPath(Path):
    for Symbol in Path:
        if Symbol == "f":
            import random

            colormode(255)
            color(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            fd(Length)
        elif Symbol == "-":
            lt(Angle)
        elif Symbol == "+":
            rt(Angle)


def ApplyPath(Rules, Path):
    Lit = [XValue for XValue in Path]
    for Index in range(len(Lit)):
        Symbol = Lit[Index]
        if Symbol == "x" or Symbol == "y":
            Lit[Index] = Rules[Symbol]
    Path = "".join(Lit)
    return Path


Rules = {"x": "x+yf+", "y": "-fx-y"}
Path = "fx"
speed(0)
for _Index in range(13):
    Path = ApplyPath(Rules, Path)
DrawPath(Path)
done()
