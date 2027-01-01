from turtle import Turtle

ALIGNMENT='center'
FONT_1=('Arial',20,'normal')
FONT_2=('Arial',15,'normal')

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()


    def game_over(self):
        self.goto(0,0)
        self.write(f"GAME OVER!!", move=False, align=ALIGNMENT, font=FONT_1)

    def level(self,level):
        self.goto(-250,250)
        self.write(f"Level={level}",move=False,align=ALIGNMENT,font=FONT_2)

