from turtle import Turtle
from config import *

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color(PADDLE_COLOR)
        self.shapesize(stretch_wid=PADDLE_WIDTH, stretch_len=PADDLE_LEN)
        self.penup()
        self.goto(position)

    def move_up(self):
        new_y = self.ycor() + PADDLE_SPEED
        if new_y < (SCREEN_HEIGHT / 2) - 50:
            self.goto(self.xcor(), new_y)

    def move_down(self):
        new_y = self.ycor() - PADDLE_SPEED
        if new_y > -(SCREEN_HEIGHT / 2) + 50:
            self.goto(self.xcor(), new_y)

    def ai_track(self, ball):
        if abs(self.ycor() - ball.ycor()) < 10:
            return

        if ball.xcor() > 0:
            if self.ycor() < ball.ycor():
                new_y = self.ycor() + AI_SPEED
                if new_y < (SCREEN_HEIGHT / 2) - 50:
                    self.goto(self.xcor(), new_y)
            else:
                new_y = self.ycor() - AI_SPEED
                if new_y > -(SCREEN_HEIGHT / 2) + 50:
                    self.goto(self.xcor(), new_y)