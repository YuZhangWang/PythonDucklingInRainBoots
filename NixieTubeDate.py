"""
@author: YuZhangWang
@date: 2022/6/23 23:08:16
@link: https://www.yuzhang.wang/
"""

import datetime
import turtle as t


def DrawGap():  # 绘制数码管间隔
    t.penup()
    t.fd(5)


def DrawLine(Draw):  # 绘制单段数码管
    DrawGap()
    t.pendown() if Draw else t.penup()
    t.fd(40)
    DrawGap()
    t.right(90)


def DrawDigit(FourthValue):  # 根据数字绘制七段数码管
    DrawLine(True) if FourthValue in [2, 3, 4, 5, 6, 8, 9] else DrawLine(False)
    DrawLine(True) if FourthValue in [0, 1, 3, 4, 5, 6, 7, 8, 9] else DrawLine(False)
    DrawLine(True) if FourthValue in [0, 2, 3, 5, 6, 8, 9] else DrawLine(False)
    DrawLine(True) if FourthValue in [0, 2, 6, 8] else DrawLine(False)
    t.left(90)
    DrawLine(True) if FourthValue in [0, 4, 5, 6, 8, 9] else DrawLine(False)
    DrawLine(True) if FourthValue in [0, 2, 3, 5, 6, 7, 8, 9] else DrawLine(False)
    DrawLine(True) if FourthValue in [0, 1, 2, 3, 4, 7, 8, 9] else DrawLine(False)
    t.left(180)
    t.penup()
    t.fd(20)


def DrawDate(Date):
    t.pencolor("red")
    for Index in Date:
        if Index == "-":
            t.write("年", font=("Arial", 18, "normal"))
            t.pencolor("green")
            t.fd(40)
        elif Index == "=":
            t.write("月", font=("Arial", 18, "normal"))
            t.pencolor("blue")
            t.fd(40)
        elif Index == "+":
            t.write("日", font=("Arial", 18, "normal"))
        else:
            DrawDigit(eval(Index))


def Main():
    t.setup(800, 350, 200, 200)
    t.penup()
    t.fd(-350)
    t.pensize(5)
    DrawDate(datetime.datetime.now().strftime("%Y-%m=%d+"))
    t.hideturtle()
    t.exitonclick()


Main()
