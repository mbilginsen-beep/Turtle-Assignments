import turtle

drawing_board=turtle.Screen()
drawing_board.bgcolor("LightGoldenrod1")
drawing_board.title("Star Drawing for Kartal")

kartal_ins=turtle.Turtle()
for x in range(5):
    if x==0:
        kartal_ins.left(72)
        kartal_ins.forward(200)
    elif x==4:
        kartal_ins.right(144)
        kartal_ins.forward(200)
        break
    else:
        kartal_ins.right(144)
        kartal_ins.forward(200)
turtle.done()