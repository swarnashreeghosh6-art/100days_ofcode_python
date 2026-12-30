from turtle import Turtle
DISTANCE=20
UP=90
DOWN=270

class Paddle(Turtle):
    def __init__(self,position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=1,stretch_len=5)
        self.penup()
        self.setpos(position)
        self.setheading(90)


    def move(self):
            self.forward(DISTANCE)

    def up(self):
        self.setheading(UP)

    def down(self):
        self.setheading(DOWN)








