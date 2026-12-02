"""
@author: YuZhangWang
@date: 2022/6/23 22:56:30
@link: https://www.yuzhang.wang/
"""

import turtle as t
from turtle import (
    color,
    down,
    goto,
    up,
)

Angle = 60  # 通过改变角度，绘制出各种多边形
t.setup(1280, 720)
t.bgcolor("black")
t.pensize(2)
RandomColor = ["red", "blue", "green", "purple", "gold", "pink"]
t.speed(0)
for Index in range(600):
    t.color(RandomColor[Index % 6])
    t.fd(Index)
    t.rt(Angle + 1)
up()
color("#0fe6ca")
goto(0, 0)
down()
t.done()
