from turtle import Turtle
ALIGNMENT='center'
FONT_1=('Arial',15,'normal')
FONT_2=('Arial',20,'normal')

class Scoreboard:
    def __init__(self):
        self.score1=Turtle()
        self.score2=Turtle()
        self.game_over=Turtle()
        self.PADDLE_1_SCORE=0
        self.PADDLE_2_SCORE=0

        for score in (self.score1,self.score2,self.game_over):
            score.hideturtle()
            score.penup()
            score.color("white")

        self.score1.goto(200,270)
        self.refresh_paddle1()
        self.score2.goto(-200,270)
        self.refresh_paddle2()

    def refresh_paddle1(self):
        self.score1.clear()
        self.score1.write(f"SCORE FOR PADDLE 1={self.PADDLE_1_SCORE}",move=False,align=ALIGNMENT,font=FONT_1)

    def refresh_paddle2(self):
        self.score2.clear()
        self.score2.write(f"SCORE FOR PADDLE 2={self.PADDLE_2_SCORE}",move=False,align=ALIGNMENT,font=FONT_1)

    def game_over(self):
        self.game_over.goto(0,0)
        self.game_over.write(f"GAME OVER!!",move=False,align=ALIGNMENT,font=FONT_2)