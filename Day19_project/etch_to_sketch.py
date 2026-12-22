import turtle
from turtle import Turtle,Screen
timmy=Turtle()
screen=Screen()
def move_forward():
    timmy.forward(10)

def move_backward():
    timmy.backward(10)

def head_left():
    timmy.left(10)

def head_right():
    timmy.right(10)

def move_counter_clockwise():
    timmy.circle(radius=100,extent=10)

def move_clockwise():
    timmy.circle(radius=-100,extent=10)

def clear():
    timmy.reset()



screen.listen()
screen.onkey(key="f",fun=move_forward)
screen.onkey(key="b",fun=move_backward)
screen.onkey(key="a",fun=move_counter_clockwise)
screen.onkey(key="d",fun=move_clockwise)
screen.onkey(key="l",fun=head_left)
screen.onkey(key="r",fun=head_right)
screen.onkey(key="c",fun=clear)


















screen.exitonclick()