import turtle
turtle.Screen().bgcolor('orange')
turtle.Screen().setup(300,400)
polygram=turtle.Turtle()
num_size=9
size_length=50
angle=360.0/num_size
for i in range(num_size):
    polygram.forward(size_length)
    polygram.right(angle)
turtle.done()