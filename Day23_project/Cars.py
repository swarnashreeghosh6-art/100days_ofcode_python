from turtle import Turtle
import random



class Car(Turtle):
    def __init__(self,r,g,b):
        super().__init__()
        self.penup()
        self.shape("square")
        self.color(r,g,b)
        self.setheading(180)
        self.shapesize(stretch_wid=1,stretch_len=2)
        self.goto(x=300,y=random.randint(-250,250))
        self.speed(0)

    def move(self,distance):
        self.forward(distance)




