"""
@author: YuZhangWang
@date: 2022/6/23 17:47:26
@link: https://www.yuzhang.wang/
"""

import datetime as d

# -*- coding:utf-8 –*-
# 用turtlr画时钟
# 以自定义shape的方式实现
import turtle as t


def Skip(Step):  # 抬笔，跳到一个地方
    t.penup()
    t.forward(Step)
    t.pendown()


def DrawClock(Radius):  # 画表盘
    t.speed(0)
    t.mode("logo")  # 以Logo坐标、角度方式
    t.hideturtle()
    t.pensize(7)
    t.home()  # 回到圆点
    for InnerIndex in range(60):
        Skip(Radius)
        if InnerIndex % 5 == 0:
            t.forward(20)
            Skip(-Radius - 20)
        else:
            t.dot(5)
            Skip(-Radius)
        t.right(6)


def MakePoint(PointName, len):  # 钟的指针，时针、分针、秒针
    t.penup()
    t.home()
    t.begin_poly()
    t.back(0.1 * len)
    t.forward(len * 1.1)
    t.end_poly()
    Poly = t.get_poly()
    t.register_shape(PointName, Poly)  # 注册为一个shape


def DrawPoint():  # 画指针
    global HourPoint, MinPoint, SecPoint, FontWriter
    MakePoint("hourPoint", 100)
    MakePoint("minPoint", 120)
    MakePoint("secPoint", 140)
    HourPoint = t.Pen()  # 每个指针是一只新turtle
    HourPoint.shape("hourPoint")
    HourPoint.shapesize(1, 1, 6)
    MinPoint = t.Pen()
    MinPoint.shape("minPoint")
    MinPoint.shapesize(1, 1, 4)
    SecPoint = t.Pen()
    SecPoint.shape("secPoint")
    SecPoint.pencolor("red")
    FontWriter = t.Pen()
    FontWriter.pencolor("gray")
    FontWriter.hideturtle()


def GetWeekName(Weekday):
    WeekName = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]
    return WeekName[Weekday]


def GetDate(Year, Month, Day):
    return "%s-%s-%s" % (Year, Month, Day)


def RealTime():
    Curr = d.datetime.now()
    CurrYear = Curr.year
    CurrMonth = Curr.month
    CurrDay = Curr.day
    CurrHour = Curr.hour
    CurrMinute = Curr.minute
    CurrSecond = Curr.second
    CurrWeekday = Curr.weekday()
    t.tracer(False)
    SecPoint.setheading(360 / 60 * CurrSecond)
    MinPoint.setheading(360 / 60 * CurrMinute)
    HourPoint.setheading(360 / 12 * CurrHour + 30 / 60 * CurrMinute)
    FontWriter.clear()
    FontWriter.home()
    FontWriter.penup()
    FontWriter.forward(80)
    # 用turtle写文字
    FontWriter.write(GetWeekName(CurrWeekday), align="center", font=("Courier", 14, "bold"))
    FontWriter.forward(-160)
    FontWriter.write(GetDate(CurrYear, CurrMonth, CurrDay), align="center", font=("Courier", 14, "bold"))
    t.tracer(True)
    print(CurrSecond)
    t.ontimer(RealTime, 100)  # 每隔100毫秒调用一次realTime()


def Main():
    t.tracer(False)
    DrawClock(160)
    DrawPoint()
    RealTime()
    t.tracer(True)
    t.mainloop()


if __name__ == "__main__":
    Main()
