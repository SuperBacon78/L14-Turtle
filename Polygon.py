import turtle
turtle.title("Polygon with 1000 Sides")
turtle.Screen().bgcolor("lightblue")
turtle.Screen().setup(width=600, height=600)
polygon = turtle.Turtle()
polygon.speed(3)
sides = 10
angle = 360 / sides
polygon.pensize()
polygon.penup()
polygon.goto (0,300)
polygon.pendown()
for _ in range(sides):
    polygon.forward(100)
    polygon.right(angle)
turtle.done()