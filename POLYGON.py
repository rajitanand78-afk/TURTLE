import turtle

t=turtle.Screen()
t.bgcolor("yellow")
t.setup(500,600)
pen=turtle.Turtle()
s=int(input("ENTER THE NUMBER OF SIDES FOR YOUR POLYGON: "))
angle=360.0/s
l=100
for i in range(s):
    pen.forward(l)
    pen.right(angle)
turtle.done()    