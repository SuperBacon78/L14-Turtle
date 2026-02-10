import turtle
screen = turtle.Screen()
screen.bgcolor("yellow")
screen.title("Spiral Pattern")
spiral = turtle.Turtle()
spiral.speed(3)
spiral.pensize(10)
size = 5
for i in range(10):
    for i in range(4):
      spiral.forward(size+2)
      spiral.right(90)
      size = size - 5
    size = size + 10
turtle.done()