from turtle import Turtle

ALIGNMENT='center'
FONT=('Arial',20,'normal')

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()


    def game_over(self):
        self.write(f"GAME OVER!!", move=False, align=ALIGNMENT, font=FONT)

