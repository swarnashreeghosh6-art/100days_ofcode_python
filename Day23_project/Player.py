from turtle import Turtle

class Player(Turtle):
    def __init__(self,position):
        super().__init__()
        self.shape("turtle")
        self.color("black")
        self.penup()
        self.goto(position)
        self.setheading(90)

    def up(self):
        self.forward(20)
        self.getscreen().update()


