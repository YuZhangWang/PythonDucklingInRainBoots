"""
@author: YuZhangWang
@date: 2022/6/23 22:59:04
@link: https://www.yuzhang.wang/
"""

# -*- coding: utf-8 -*-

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

Length = 5
Angle = -60
setup(1280, 720)
up()

goto(-640, -350)
down()


def DrawPath(Path):
    for Symbol in Path:
        if Symbol == "A" or Symbol == "B":
            import random

            colormode(255)
            color(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            forward(Length)
        elif Symbol == "-":
            right(Angle)
        elif Symbol == "+":
            left(Angle)
    ht()


def ApplyRules(Path, Rules):
    Lit = [_ for _ in Path]
    for Index in range(len(Lit)):
        Symbol = Lit[Index]
        if Symbol in Rules:
            Lit[Index] = Rules[Symbol]
    Path = "".join(Lit)
    return Path


Rules = {"A": "B-A-B", "B": "A+B+A"}
Path = "A"
speed(0)
for _Index in range(7):
    Path = ApplyRules(Path, Rules)
DrawPath(Path)
up()
goto(0, -340)
Angle = 60
down()
DrawPath(Path)
up()
goto(0, -340)
Angle = -60
down()
DrawPath(Path)
