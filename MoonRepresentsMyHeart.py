"""

@author: YuZhangWang

@date: 2022/6/23 23:00:17

@link: https://www.yuzhang.wang/

"""


# -*- coding: utf-8 -*-

import turtle as t

from turtle import (
    begin_fill,
    bgcolor,
    circle,
    color,
    done,
    down,
    end_fill,
    fd,
    goto,
    ht,
    lt,
    pensize,
    setup,
    speed,
    up,
    write,
)


def Gotopos(XValue, YValue):
    up()

    goto(XValue, YValue)

    down()

    ht()


def Author():
    pensize(2)

    Gotopos(610, -315)

    lt(-90)

    fd(80)

    pensize(1)

    lt(-270)


def ApplyRules(Path, Rules):
    L = [_ for _ in Path]

    for Index in range(len(L)):
        Symbol = L[Index]

        if Symbol == "F":
            L[Index] = Rules[Symbol]

        if Symbol == "X":
            L[Index] = Rules[Symbol]

    Path = "".join(L)

    return Path


def DrawPath(Path):
    PosList, AngleList = [], []

    for Symbol in Path:
        if Symbol == "F":
            t.forward(Length)

        elif Symbol == "+":
            t.left(Angle)

        elif Symbol == "-":
            t.rt(Angle)

        elif Symbol == "[":
            PosList.append(t.pos())

            AngleList.append(t.heading())

        elif Symbol == "a":
            t.pensize(3)

            t.color("#867b68")

        elif Symbol == "b" or Symbol == "c":
            t.pensize(2)

            t.color("#867b68")

        elif Symbol == "]":
            t.up()

            t.home()

            t.goto(PosList.Pop())

            t.left(AngleList.Pop())

            t.down()


def Writez(XValue, YValue, String, Size=56, font="华文行楷"):
    Gotopos(XValue, YValue)

    write(String, font=(font, Size))


setup(1280, 800)

speed(5)

bgcolor("#9c917f")

color("#afa697")

begin_fill()

Gotopos(0, -400)

circle(400)

end_fill()

Author()

color("#7d776d")

Text = "愿天化作比翼鸟"

S2 = "在地愿为连理枝"

for Index in range(len(Text)):
    Writez(560, 350 - Index * 50, Text[Index], 36)

for Index in range(len(S2)):
    Writez(460, 350 - Index * 50, S2[Index], 36)

color("#888475")

Writez(-50, 100, "我")

Writez(-50, 40, "的")

Writez(-160, 0, "心", 96)

Writez(-50, 0, "月", 176)

Writez(33, -30, "代", 62)

Writez(-18, -95, "表", 78)

Writez(-213, -210, "亮", 196)


Gotopos(249, -26)

color("#867b68")

speed(0)

Gotopos(-650, -100)

Length = 6

Path = "F"

Angle = 27

Rules = {"F": "aFF[b-F++F][c+F--F]c++F--F", "X": "aFF+[b+F]+[c-F]"}


for _ in range(4):
    Path = ApplyRules(Path, Rules)

DrawPath(Path)

Gotopos(570, -330)

done()
