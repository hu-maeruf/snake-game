from turtle import Turtle

class Scoreboard:
    def __init__(self):
        super().__init__()
        self.score_text = Turtle(visible=False)
        self.pause = Turtle(visible=False)
        self.game_over = Turtle(visible=False)
        self.space_continue = Turtle(visible=False)
        self.score = 0
        self.score_board()

    def prepare_turtle(self, turtle_obj):
        turtle_obj.penup()

    def score_board(self):
        self.score_text.color("yellow")
        self.prepare_turtle(self.score_text)
        self.show_score()

    def show_pause(self):
        self.pause.color("blue")
        self.prepare_turtle(self.pause)
        self.pause_write()

    def show_game_over(self):
        self.game_over.color("red")
        self.prepare_turtle(self.game_over)
        self.game_over.goto(0,0)
        self.game_over.write("GAME OVER", align="center", font=("Courier", 25, "normal"))

    def show_score(self):
        self.score_text.goto(0, 270)
        self.score_text.write(f"Score: {self.score}", align="center", font=("Courier", 15, "normal"))

    def pause_write(self):
        self.pause.goto(0,60)
        self.pause.write("PAUSED", align="center", font=("Courier", 20, "normal"))

        self.space_continue.color("blue")
        self.prepare_turtle(self.space_continue)
        self.space_continue.goto(0,-20)
        self.space_continue.write("Press Space to Continue", align="center", font=("Courier", 15, "normal"))

    def increase_score(self):
        self.score_text.clear()
        self.score += 1
        self.show_score()

    def hide_pause(self):
        self.pause.clear()
        self.space_continue.clear()