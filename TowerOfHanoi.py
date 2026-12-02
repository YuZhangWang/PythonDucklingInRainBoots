"""
@author: YuZhangWang
@date: 2022/6/23 23:05:08
@link: https://www.yuzhang.wang/
"""

import turtle


class Stack:
    def __init__(self):
        self.items = []

    def IsEmpty(self):
        return len(self.items) == 0

    def Push(self, Item):
        self.items.append(Item)

    def Pop(self):
        return self.items.Pop()

    def Peek(self):
        if not self.IsEmpty():
            return self.items[len(self.items) - 1]

    def Size(self):
        return len(self.items)


def Drawpole3():  # 画出汉诺塔的poles
    Time = turtle.Turtle()
    Time.hideturtle()

    def Drawpole1(DeepIndex):
        Time.up()
        Time.pensize(10)
        Time.speed(100)
        Time.goto(400 * (DeepIndex - 1), 100)
        Time.down()
        Time.goto(400 * (DeepIndex - 1), -100)
        Time.goto(400 * (DeepIndex - 1) - 20, -100)
        Time.goto(400 * (DeepIndex - 1) + 20, -100)

    Drawpole1(0)  # 画出汉诺塔的poles[0]
    Drawpole1(1)  # 画出汉诺塔的poles[1]
    Drawpole1(2)  # 画出汉诺塔的poles[2]


def CreatPlates(Count):  # 制造n个盘子
    Plates = [turtle.Turtle() for Index in range(Count)]
    for Index in range(Count):
        Plates[Index].up()
        Plates[Index].hideturtle()
        Plates[Index].shape("square")
        Plates[Index].shapesize(1, 8 - Index)
        Plates[Index].goto(-400, -90 + 20 * Index)
        Plates[Index].showturtle()
    return Plates


def PoleStack():  # 制造poles的栈
    Poles = [Stack() for Index in range(3)]
    return Poles


def MoveDisk(Plates, Poles, Fp, Tp):  # 把poles[fp]顶端的盘子plates[mov]从poles[fp]移到poles[tp]
    Mov = Poles[Fp].Peek()
    Plates[Mov].goto((Fp - 1) * 400, 150)
    Plates[Mov].goto((Tp - 1) * 400, 150)
    L = Poles[Tp].Size()  # 确定移动到底部的高度（恰好放在原来最上面的盘子上面）
    Plates[Mov].goto((Tp - 1) * 400, -90 + 20 * L)


def MoveTower(Plates, Poles, Height, FromPole, ToPole, WithPole):  # 递归放盘子
    if Height >= 1:
        MoveTower(Plates, Poles, Height - 1, FromPole, WithPole, ToPole)
        MoveDisk(Plates, Poles, FromPole, ToPole)
        Poles[ToPole].Push(Poles[FromPole].Pop())
        MoveTower(Plates, Poles, Height - 1, WithPole, ToPole, FromPole)


Myscreen = turtle.Screen()
Drawpole3()
Count = int(input("请输入汉诺塔的层数并回车:\n"))
Plates = CreatPlates(Count)
Poles = PoleStack()
for Index in range(Count):
    Poles[0].Push(Index)
MoveTower(Plates, Poles, Count, 0, 2, 1)
Myscreen.exitonclick()
