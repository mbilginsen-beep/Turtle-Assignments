import turtle

drawing_board=turtle.Screen()
drawing_board.bgcolor("light blue")
drawing_board.title("Drawing Board")

bilgin=turtle.Turtle()
bilgin.color("black")

def draw():
     bilgin.forward(100)
def turn_l():
     bilgin.left(10)
def turn_r():
     bilgin.right(10)
def clear_screen():
     bilgin.clear()
def pen_up():
     bilgin.penup()
def pen_down():
     bilgin.pendown()
def home():
     bilgin.penup()
     bilgin.home()
     bilgin.pendown()

drawing_board.listen()
drawing_board.onkey(fun=draw, key="space")
drawing_board.onkey(fun=turn_l,key="Left")
drawing_board.onkey(fun=turn_r,key="Right")
drawing_board.onkey(fun=clear_screen,key="c")
drawing_board.onkey(fun=pen_up,key="u")
drawing_board.onkey(fun=pen_down,key="d")
drawing_board.onkey(fun=home,key="h")


turtle.mainloop()