from turtle import Turtle, Screen
import random

window = Screen()
window.setup(width=1000, height=650)
window.screensize(1000, 650)
window.bgcolor("black")

sam = Turtle()
sam.shape("turtle")
sam.color("white")
sam.pensize(5)
sam.speed("fast")


tom = Turtle()
tom.shape("square")
tom.color("orange")
tom.pensize(5)
tom.speed("fast")





angles = [0, 90, 180, 270]
distances = [20, 30, 40, 50, 60, 70, 80]
ranges = [5, 10, 15, 20]

def draw_random(turtle_name):
  
  for _ in range(random.choice(ranges)):
    turtle_name.forward(random.choice(distances))
    turtle_name.left(random.choice(angles))
    


draw_random(sam)
draw_random(tom)


window.exitonclick()