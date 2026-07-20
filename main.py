from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard

class Game:
    def __init__(self):
        self.snake = Snake()
        self.food = Food()
        self.scoreboard = Scoreboard()
        self.is_game_on = True
        self.is_paused = False

    def update_game(self):
        if not self.is_paused:
            self.snake.move()
            self.check_food()
            self.check_collision_wall()
            self.check_collision_self()

    def check_food(self):
        if self.snake.head.distance(self.food) < 15:
            self.food.refresh()
            self.scoreboard.increase_score()
            self.snake.extend()

    def check_collision_wall(self):
        if self.snake.head.xcor() > 280 or self.snake.head.xcor() < -280 or self.snake.head.ycor() > 280 or self.snake.head.ycor() < -280:
            self.scoreboard.show_game_over()
            self.is_game_on = False

    def check_collision_self(self):
        for segment in self.snake.segments[1:]:
            if segment.distance(self.snake.head) < 10:
                self.scoreboard.show_game_over()
                self.is_game_on = False

    def toggle_pause(self):
        if not self.is_game_on:
            return

        self.is_paused = not self.is_paused
        if self.is_paused:
            self.scoreboard.show_pause()
        else:
            self.scoreboard.hide_pause()

screen = Screen()
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.title("Snake Game")
screen.tracer(0)

game = Game()

screen.listen()
screen.onkey(game.snake.up, "Up")
screen.onkey(game.snake.down, "Down")
screen.onkey(game.snake.left, "Left")
screen.onkey(game.snake.right, "Right")
screen.onkey(game.toggle_pause, "space")

while game.is_game_on:
    game.update_game()
    screen.update()
    time.sleep(0.1)

screen.exitonclick()