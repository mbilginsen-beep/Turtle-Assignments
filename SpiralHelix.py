import turtle

turtle_screen=turtle.Screen()
turtle_screen.bgcolor("white")
turtle_screen.title("Spiral Helix")

turtle_ins=turtle.Turtle()
turtle_ins.color("red")
turtle_ins.speed(0)
turtle_color=["red","green","blue","orange","purple"]

for i in range(10):
    turtle_ins.pencolor(turtle_color[i%5])
    turtle_ins.circle(10*i)
    turtle_ins.circle(-10*i)
    turtle_ins.left(i)

# turtle.done()
turtle.mainloop()