from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Scoreboard

class Game:
    def __init__(self):
        self.screen = Screen()
        self.screen.bgcolor("black")
        self.screen.setup(width=600, height=600)
        self.screen.title("Snake Game")
        self.screen.tracer(0)
        self.snake = Snake()
        self.food = Food()
        self.scoreboard = Scoreboard()
        self.is_game_on = True
        self.is_paused = False
        self.delay = self.difficulty_level()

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
            self.end_game()

    def check_collision_self(self):
        for segment in self.snake.segments[1:]:
            if segment.distance(self.snake.head) < 10:
                self.end_game()

    def toggle_pause(self):
        if not self.is_game_on:
            return

        self.is_paused = not self.is_paused
        if self.is_paused:
            self.scoreboard.show_pause()
        else:
            self.scoreboard.hide_pause()

    def end_game(self):
        self.scoreboard.show_game_over()
        self.is_game_on = False

    def difficulty_level(self):
        while True:
            user_input = self.screen.textinput("Choose difficulty", "Enter: easy, medium, hard: ")
            if user_input is None:
                return 0.15
            user_input = user_input.lower()
            if user_input == "easy":
                return 0.3
            elif user_input == "medium":
                return 0.15
            elif user_input == "hard":
                return 0.05

game = Game()

game.screen.listen()
game.screen.onkey(game.snake.up, "Up")
game.screen.onkey(game.snake.down, "Down")
game.screen.onkey(game.snake.left, "Left")
game.screen.onkey(game.snake.right, "Right")
game.screen.onkey(game.toggle_pause, "space")

while game.is_game_on:
    game.update_game()
    game.screen.update()
    time.sleep(game.delay)

game.screen.exitonclick()