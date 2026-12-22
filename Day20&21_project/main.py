from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard
screen=Screen()
screen.bgcolor("black")
screen.setup(height=700,width=700)
screen.title("SNAKE GAME")
screen.tracer(0)
sammy=Snake()
food=Food()
score=Scoreboard()



screen.listen()
screen.onkey(sammy.up,"Up")
screen.onkey(sammy.down,"Down")
screen.onkey(sammy.left,"Left")
screen.onkey(sammy.right,"Right")


game_on=True
while game_on:
    screen.update()
    time.sleep(0.1)
    sammy.move()

    if sammy.head.distance(food) < 15:
        score.score+=1
        score.refresh()
        sammy.extend()
        food.refresh()

    if sammy.head.xcor()>=350 or sammy.head.xcor()<=-350 or sammy.head.ycor()>=350 or sammy.head.ycor()<=-350:
        score.game_over()
        game_on=False

    collision_parts=[]
    for i in sammy.segments[1:]:
        # if i==sammy.head:
        #     pass
        if sammy.head.distance(i) < 10:
            game_on=False
            score.game_over()































screen.exitonclick()
