"""
@author: YuZhangWang
@date: 2022/6/23 17:48:05
@link: https://www.yuzhang.wang/
"""

from random import random, randint
from turtle import (
    Screen,
    Turtle,
)

Screen = Screen()
Width, Height = 800, 600
Screen.setup(Width, Height)
Screen.bgcolor("black")
Screen.mode("logo")
Screen.delay(0)  # 这里要设为0，否则很卡
Time = Turtle(visible=False, shape="circle")
Time.pencolor("white")
Time.fillcolor("white")
Time.penup()
Time.setheading(-90)
Time.goto(Width / 2, randint(-Height / 2, Height / 2))
Stars = []
for _Index in range(200):
    Star = Time.clone()
    Text = random() / 3
    Star.shapesize(Text, Text)
    Star.speed(int(Text * 10))
    Star.setx(Width / 2 + randint(1, Width))
    Star.sety(randint(-Height / 2, Height / 2))
    Star.showturtle()
    Stars.append(Star)
while True:
    for Star in Stars:
        Star.setx(Star.xcor() - 3 * Star.speed())
        if Star.xcor() < -Width / 2:
            Star.hideturtle()
            Star.setx(Width / 2 + randint(1, Width))
            Star.sety(randint(-Height / 2, Height / 2))
            Star.showturtle()
