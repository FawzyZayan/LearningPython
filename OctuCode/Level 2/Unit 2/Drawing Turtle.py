from turtle import Turtle, Screen

sam = Turtle()
window = Screen()

window.setup(width=1500, height=780)
window.screensize(1275, 1000)
window.bgcolor("black")

sam.shape("turtle")
sam.color("white")
sam.pensize(3)
sam.speed("fastest")

def draw_circles():
  sam.penup()
  sam.goto(-500, -250)
  sam.pendown()
  for _ in range(10):
    sam.circle(50)
    sam.left(360 / 10)
    
def draw_squares():
  sam.penup()
  sam.goto(75, 0)
  sam.pendown()
  for _ in range(10):
    for _ in range(4):
      sam.forward(80)
      sam.left(90)
    sam.left(360 / 10)
    
def draw_triangles():
  sam.penup()
  sam.goto(650, 250)
  sam.pendown()
  for _ in range(10):
    for _ in range(3):
      sam.forward(100)
      sam.left(120)
    sam.left(360 / 10)
    
    
draw_circles()
draw_squares()
draw_triangles()

window.exitonclick()