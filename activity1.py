import turtle

#creating canvas
turtle.Screen().bgcolor("orange")

SC = turtle.Screen()
SC.setup(400,300)

turtle.title("wlecome to turtle window")

#turtle object creation
board = turtle.Turtle()

#cerating a square
for i in range(4):
    board.forward(100)
    board.left(90)
    i=i+1
turtle.done()