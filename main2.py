import turtle as t
import random
tim=t.Turtle()

directions=[0,90,180,270]
colors = [
    "red", "orange", "yellow", "green",
    "blue", "purple", "pink", "brown",
    "cyan", "magenta"
]
tim.pensize(15)
tim.speed("fastest")

for _ in range(200):
    tim.color(random.colors)
    tim.forward(30)
    tim.setheading(random.choice(directions))