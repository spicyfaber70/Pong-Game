from turtle import Turtle
from config import *

FONT = ("Courier", 80, "normal")
FONT_GAME_OVER = ("Courier", 40, "bold")

class Interface(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        
        self._draw_net()
        self.update_scoreboard()

    def _draw_net(self):
        net_painter = Turtle()
        net_painter.color("white")
        net_painter.hideturtle()
        net_painter.penup()
        net_painter.pensize(2)
        net_painter.goto(0, SCREEN_HEIGHT/2)
        net_painter.setheading(270)
        
        while net_painter.ycor() > -SCREEN_HEIGHT/2:
            net_painter.pendown()
            net_painter.forward(10)
            net_painter.penup()
            net_painter.forward(20)

    def update_scoreboard(self):
        self.clear()
        self.goto(-100, 200)
        self.write(self.l_score, align="center", font=FONT)
        self.goto(100, 200)
        self.write(self.r_score, align="center", font=FONT)

    def point_left(self):
        self.l_score += 1
        self.update_scoreboard()
        return self.l_score >= WINNING_SCORE

    def point_right(self):
        self.r_score += 1
        self.update_scoreboard()
        return self.r_score >= WINNING_SCORE

    def game_over(self, winner):
        self.goto(0, 0)
        self.write(f"GAME OVER\n{winner} WINS", align="center", font=FONT_GAME_OVER)