from Player import Player
from turtle import Screen
from Cars import Car
import random
import time
from Scoreboard import Scoreboard

initial_step=7
increment=5
speed=initial_step

scoreboard=Scoreboard()

cars=[]
screen=Screen()
screen.listen()
screen.colormode(255)
screen.setup(width=600,height=600)
screen.tracer(0)


player=Player((0,-280))
screen.update()

screen.onkey(player.up, "Up")
r = random.randint(0, 150)
g = random.randint(0, 150)
b = random.randint(0, 150)
car = Car(r, g, b)
cars.append(car)

passes=[]
game_on=True
while game_on:
    time.sleep(0.1)
    screen.update()
    if random.randint(1,6)==1:
        r = random.randint(0, 150)
        g = random.randint(0, 150)
        b = random.randint(0, 150)
        car = Car(r, g, b)
        cars.append(car)
    for car in cars:
        car.move(speed)

    for c in cars:
        if player.distance(c)<=20 and player.distance(c)<=30:
            scoreboard.game_over()
            game_on=False

    if player.ycor()>=250:
        passes.append(1)
        scoreboard.level(len(passes))
        player.goto(0,-280)
        speed+=len(passes)*increment


























screen.exitonclick()