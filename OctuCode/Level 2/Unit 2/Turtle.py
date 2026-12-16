from turtle import Turtle, Screen

sam = Turtle()
window = Screen()

sam.shape("turtle")
sam.color("red")

for _ in range(4):
  sam.forward(100)
  sam.left(90)
  
_

sam.color("black")
for _ in range(3):
  sam.forward(100)
  sam.left(120)
  
_


sam.color("blue")
sam.circle(100)


sam.color("yellow")
sam.penup()
sam.forward(100)
sam.pendown()
sam.pensize(10)
sam.pencolor("green")
sam.forward(100)

window.exitonclick()