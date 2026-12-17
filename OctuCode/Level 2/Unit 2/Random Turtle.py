import random
from turtle import Turtle, Screen

sam = Turtle()
window = Screen()


colors = ["red", "black", "grey", "blue", "gold", "green", "orange", "purple"]
fonts = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
turtle_shapes = ["turtle", "triangle", "classic", "circle", "arrow"]

sam.speed("slow")

def draw_a_square():
  for _ in range(4):
    sam.color(random.choice(colors))
    sam.pensize(random.choice(fonts))
    sam.shape(random.choice(turtle_shapes))
    sam.forward(200)
    sam.left(90)
    
draw_a_square()


window.exitonclick()