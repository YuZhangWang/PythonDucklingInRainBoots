"""
@author: YuZhangWang
@date: 2022/6/23 22:55:17
@link: https://www.yuzhang.wang/
"""

# !/usr/bin/env python
# coding=utf-8

import random
import turtle
from time import sleep


# 画樱花的躯干(60,t)
def Tree(BranchLen, Time):
    sleep(0.0005)
    if BranchLen > 3:
        if 8 <= BranchLen <= 12:
            if random.randint(0, 2) == 0:
                Time.color("snow")  # 白
            else:
                Time.color("lightcoral")  # 淡珊瑚色
            Time.pensize(BranchLen / 3)
        elif BranchLen < 8:
            if random.randint(0, 1) == 0:
                Time.color("snow")
            else:
                Time.color("lightcoral")  # 淡珊瑚色
            Time.pensize(BranchLen / 2)
        else:
            Time.color("sienna")  # 赭(zhě)色
            Time.pensize(BranchLen / 10)  # 6
        Time.forward(BranchLen)
        FirstValue = 1.5 * random.random()
        Time.right(20 * FirstValue)
        SecondValue = 1.5 * random.random()
        Tree(BranchLen - 10 * SecondValue, Time)
        Time.left(40 * FirstValue)
        Tree(BranchLen - 10 * SecondValue, Time)
        Time.right(20 * FirstValue)
        Time.up()
        Time.backward(BranchLen)
        Time.down()


# 掉落的花瓣
def Petal(MiddleValue, Time):
    for _Index in range(MiddleValue):
        FirstValue = 200 - 400 * random.random()
        SecondValue = 10 - 20 * random.random()
        Time.up()
        Time.forward(SecondValue)
        Time.left(90)
        Time.forward(FirstValue)
        Time.down()
        Time.color("lightcoral")  # 淡珊瑚色
        Time.circle(1)
        Time.up()
        Time.backward(FirstValue)
        Time.right(90)
        Time.backward(SecondValue)


def Main():
    # 绘图区域
    Time = turtle.Turtle()
    # 画布大小
    Width = turtle.Screen()
    Time.hideturtle()  # 隐藏画笔
    Time.getscreen().tracer(5, 0)
    Width.screensize(bg="wheat")  # wheat小麦
    Time.left(90)
    Time.up()
    Time.backward(150)
    Time.down()
    Time.color("sienna")
    # 画樱花的躯干
    Tree(60, Time)
    # 掉落的花瓣
    Petal(200, Time)
    Width.exitonclick()


Main()
