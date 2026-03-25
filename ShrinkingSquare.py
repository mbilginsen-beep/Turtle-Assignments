import turtle

turtle_screen=turtle.Screen()
turtle_screen.bgcolor("light green")
turtle_screen.title("Shrinking Square")

turtle_instance=turtle.Turtle()
turtle_instance.color("blue")

def shrinking_square(size):
    for i in range(4):
        turtle_instance.forward(size)
        turtle_instance.left(90)
        size=size-5

for i in range(10):
    shrinking_square(200-i*20)

turtle.done()
