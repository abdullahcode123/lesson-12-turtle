import  turtle
mw=turtle.Screen()
mw.bgcolor('lightpink')
mw.title("Turtle")
my_pen = turtle.Turtle()

size = 0

while True: #iterate loop

 for i in range(4):

  my_pen.forward(size + 1)

  my_pen.left(90)

  size = size - 5

  size = size + 1