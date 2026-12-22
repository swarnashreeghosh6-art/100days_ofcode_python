from turtle import Turtle
ALIGNMENT='center'
FONT_1=('Arial',15,'normal')
FONT_2=('Arial',20,'normal')

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.hideturtle()
        self.goto(0,320)
        self.refresh()

    def refresh(self):
        self.clear()
        self.pencolor("white")
        self.write(f"SCORE={self.score}",move=False,align=ALIGNMENT,font=FONT_1)

    def game_over(self):
        self.goto(0,0)
        self.write(f"GAME OVER!!",move=False,align=ALIGNMENT,font=FONT_2)



