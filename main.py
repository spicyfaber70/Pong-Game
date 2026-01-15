from turtle import Screen
from paddle import Paddle
from ball import Ball
from ui import Interface
from config import *
import time

class PongGame:
    def __init__(self):
        self.screen = Screen()
        self._setup_screen()
        
        self.r_paddle = Paddle((350, 0)) 
        self.l_paddle = Paddle((-350, 0))
        self.ball = Ball()
        self.ui = Interface()
        
        self.is_running = True

    def _setup_screen(self):
        self.screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
        self.screen.bgcolor(BG_COLOR)
        self.screen.title(TITLE)
        self.screen.tracer(0)
        self.screen.listen()

    def _setup_inputs(self):
        self.screen.onkey(self.l_paddle.move_up, "w")
        self.screen.onkey(self.l_paddle.move_down, "s")
        self.screen.onkey(self.l_paddle.move_up, "Up")
        self.screen.onkey(self.l_paddle.move_down, "Down")
        self.screen.onkey(self.quit_game, "Escape")

    def quit_game(self):
        self.is_running = False

    def run(self):
        self._setup_inputs()
        
        while self.is_running:
            time.sleep(self.ball.move_speed)
            self.screen.update()
            
            self.ball.move()
            
            # Ai's movement
            self.r_paddle.ai_track(self.ball)

            if self.ball.ycor() > 280 or self.ball.ycor() < -280:
                self.ball.bounce_y()

            # only bounce if ball is actually moving towards the paddle            
            # right paddle (AI) hit
            if (self.ball.distance(self.r_paddle) < 50 and 
                self.ball.xcor() > 320 and 
                self.ball.x_move > 0):
                self.ball.bounce_x()

            # left Paddle (user) hit
            if (self.ball.distance(self.l_paddle) < 50 and 
                self.ball.xcor() < -320 and 
                self.ball.x_move < 0):
                self.ball.bounce_x()

            # AI misses (player point)
            if self.ball.xcor() > 380:
                self.ball.reset_position()
                game_won = self.ui.point_left()
                if game_won:
                    self.ui.game_over("PLAYER")
                    self.is_running = False

            # player misses (AI point)
            if self.ball.xcor() < -380:
                self.ball.reset_position()
                game_won = self.ui.point_right()
                if game_won:
                    self.ui.game_over("AI")
                    self.is_running = False

        self.screen.exitonclick()

if __name__ == "__main__":
    game = PongGame()
    game.run()