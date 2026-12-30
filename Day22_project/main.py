from turtle import Screen
import time
from paddle import Paddle
from Ball import Ball
from scoreboard import Scoreboard
import random


POSITION_1=(280,0)
POSITION_2=(-280,0)
screen=Screen()
screen.bgcolor("black")
screen.setup(height=600,width=800)
screen.title("PONG")
screen.tracer(0)
paddle_1=Paddle(POSITION_1)
paddle_2=Paddle(POSITION_2)
ball=Ball()

score=Scoreboard()
screen.listen()
screen.onkey(paddle_1.up, "Up")
screen.onkey(paddle_1.down, "Down")
screen.onkey(paddle_2.up, "w")
screen.onkey(paddle_2.down, "s")


ball.setheading(random.uniform(0,360))
game_on=True
while game_on:
    #PADDLE MOVEMENT
    screen.update()
    time.sleep(0.1)
    paddle_1.move()
    paddle_2.move()

    if paddle_1.ycor()>=250 or paddle_1.ycor()<=-250 or paddle_2.ycor()>=250 or paddle_2.ycor()<=-250:
        score.game_over()
        game_on=False

    #BALL MOVEMENT
    ball.move()
    if ball.get_xcor()<=-390 or ball.get_xcor()>=390:
        ball.bounce(180-ball.heading())
    if ball.get_ycor() >= 290 or ball.get_ycor() <= -290:
        ball.bounce(360-ball.heading())

    #COLLISION OF BALL WITH PADDLES
    if ball.distance(paddle_1) < 50 and ball.xcor() > paddle_1.xcor() - 20:
        ball.bounce(180 - ball.heading())
        score.PADDLE_1_SCORE += 1
        score.refresh_paddle1()

    if ball.distance(paddle_2) < 50 and ball.xcor() < paddle_2.xcor() + 20:
        ball.bounce(180 - ball.heading())
        score.PADDLE_2_SCORE += 1
        score.refresh_paddle2()

    #BALL BOUNDARY
    # if ball.xcor()>270 or ball.xcor()<-270:
    #     ball.bounce(180 - ball.heading())


    #COLLISION OF BALL WITH PADDLE 2
    # if 20 <= ball.distance(paddle_2) < (math.sqrt(2600) + 10):
    #     ball.bounce(180 - ball.heading())
    #     score.PADDLE_2_SCORE += 1
    #     score.refresh_paddle2()
    #
    # elif ball.distance(paddle_2) == (10 + math.sqrt(2600)):
    #     ball.bounce(180 + ball.heading())
    #     score.PADDLE_2_SCORE += 1
    #     score.refresh_paddle2()
    #
    # elif 60 <= ball.distance(paddle_2) < (10 + math.sqrt(2600)):
    #     ball.bounce(360 - ball.heading())
    #     score.PADDLE_2_SCORE += 1
    #     score.refresh_paddle2()



















screen.exitonclick()
