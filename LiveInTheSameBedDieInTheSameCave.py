"""
@author: YuZhangWang
@date: 2022/6/23 23:01:16
@link: https://www.yuzhang.wang/
"""

# -*- coding: utf-8 -*-

import random
from turtle import (
    bgcolor,
    color,
    colormode,
    down,
    goto,
    ht,
    reset,
    setup,
    up,
    write,
)

String = [
    "\n守一段情 念一个人",
    "\n时光不老 我们不散",
    "\n厮守终生 不离不弃",
    "\n天暗下来 你就是光",
    "\n亡魂溺海 止于终老",
    "\n生死挈阔 与子成说",
    "\n柔情似水 佳期如梦",
    "\n我中有你 你中有我",
    "\n青山不老 为雪白头",
    "\n心若向阳 无畏悲伤",
    "\n一人一心 白首不离",
    "\n心如荒岛 囚我终老",
    "\n我的世界 只有你懂",
    "\n你若安好 便是晴天",
    "\n心有灵犀 一点就通",
    "\n厮守海角 非你不娶",
    "\n执子的手 漫漫的走",
    "\n执子之手 与子偕老",
    "\n山河拱手 为君一笑",
    "\n红尘初妆 山河无疆",
    "\n千秋功名 一世葬你",
    "\n既不回头 何必不忘",
    "\n既然无缘 何须誓言",
    "\n今日种种 似水无痕",
    "\n明夕何夕 君已陌路",
    "\n才会相思 便害相思",
    "\n人来人往 繁华似锦",
    "\n回首万年 情衷伊人",
    "\n生能尽欢 死亦无憾",
    "\n执手若无 泪溅花上",
    "\n花开花落 人世无常",
    "\n入我心者 待以君王",
    "\n为醉而醉 似醉非醉",
    "\n伤心鸿影 爱已惘然",
    "\n只要你要 只要我有",
    "\n日久生情 日久情疏",
    "\n忧佳相随 风雨无悔",
    "\n有生之年 誓死娇宠\n引喻山河 指日可诚",
    "\n水上鸳鸯 云中翡翠",
    "\n天荒地老 海誓山盟",
    "\n生则同寝 死则同穴",
    "\n生有此女 夫复何求",
]
setup(1280, 720)  # 设置窗口大小
colormode(255)  # 使用的颜色模式, 整数还是小数
up()
FirstValue, SecondValue = -500, 280
goto(FirstValue, SecondValue)
bgcolor("black")

down()


def Width(String, SecondValue):
    bgcolor(
        random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)
    )  # 随机生成RGB值, 每次调用函数改变背景颜色
    for Index in range(len(String)):
        up()
        goto(FirstValue + 100 * Index, SecondValue)
        down()
        Size = random.randint(12, 68)  # 随机字体大小
        color(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))  # 随机字体颜色
        write(String[Index], align="center", font=("楷体", Size))


for DeepIndex in range(4):
    for Index in range(7):
        Width(String[Index + 7 * DeepIndex], SecondValue - 100 * Index)
    reset()  # 清屏

for Index in range(7):
    Width(String[Index + 7 * 4], SecondValue - 100 * Index)
up()
color("#262626;")
goto(-600, 300)
write("Author:Mifen", font=("微软雅黑", 18))
goto(-600, 250)
write("E-mail :2952277346@qq.com", font=("微软雅黑", 18))
goto(-600, 200)
write("Code :https://github.com/Amd794/Python123", font=("微软雅黑", 18))
goto(-600, -350)
down()
ht()
