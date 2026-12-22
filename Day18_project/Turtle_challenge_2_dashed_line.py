from turtle import Turtle,Screen

timmy=Turtle()
timmy.shape("turtle")
timmy.color("PaleVioletRed4")
for i in range(15):
    timmy.forward(10)
    timmy.penup()
    timmy.forward(10)
    timmy.pendown()

screen=Screen()
screen.exitonclick()