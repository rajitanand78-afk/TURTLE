import turtle

w=turtle.Screen()
w.bgcolor("Aqua")
w.setup(500,500)
pen=turtle.Turtle()
step=1
while True:
    for i in range(3):
        pen.fd(step)
        pen.left(120)
        step+=6