from turtle import Turtle
import random

distance=10

x_cor=random.uniform(-390,390)
y_cor=random.uniform(-290,290)

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.setpos(x_cor,y_cor)

    def move(self):
        self.forward(distance)

    def bounce(self,angle):
        self.setheading(angle)

    # def bounce_x(self):
    #     self.setheading(180 - self.heading())

    def get_xcor(self):
        return self.xcor()

    def get_ycor(self):
        return self.ycor()


