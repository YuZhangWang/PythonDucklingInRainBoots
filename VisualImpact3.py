"""
@author: YuZhangWang
@date: 2022/6/23 22:57:44
@link: https://www.yuzhang.wang/
"""

import time
from turtle import (
    circle,
    colormode,
    forward,
    goto,
    left,
    pencolor,
    pendown,
    penup,
    right,
    speed,
)

speed(0)
colormode(255)
Clrs = [
    "MidnightBlue",
    "Navy",
    "DarkBlue",
    "MediumBlue",
    "RoyalBlue",
    "MediumSlateBlue",
    "CornflowerBlue",
    "DodgerBlue",
    "DeepskyBlue",
    "LightSkyBlue",
    "SkyBlue",
    "LightBlue",
]

time.sleep(2)

for _InnerIndex in range(120):
    Cn = 0
    ThirdValue = 30
    SixthValue = 70

    for _Index in range(12):
        pencolor(Clrs[Cn])
        circle(ThirdValue)
        left(90)
        penup()
        forward(SixthValue)
        right(90)
        pendown()
        ThirdValue = ThirdValue * 0.8
        SixthValue = SixthValue * 0.8
        circle(ThirdValue)
        Cn = Cn + 1

    penup()
    goto(0, 0)
    forward(5)
    right(3)
    pendown()
