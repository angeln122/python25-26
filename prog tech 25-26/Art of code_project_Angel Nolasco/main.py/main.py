import turtle
from myfunctions import *
import random
turtle.tracer(0)
jump(0,0)
turtle.bgcolor("black")
bob = turtle.Turtle()
bob.pensize(2)
colors = ["red", "orange", "yellow", "lime", "cyan", "magenta", "white", "pink"]
for times in range(756):
       bob.pencolor(random.choice(colors))
       bob.forward(times)
       bob.right(210)
