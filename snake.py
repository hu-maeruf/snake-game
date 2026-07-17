from turtle import Turtle

STARTING_POSITIONS = [(0,0), (-20,0), (-40,0)]
MOVE_DISTANCE = 20

class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()

    def create_snake(self):
        for position in STARTING_POSITIONS:
            segment = Turtle(shape="square")
            segment.color("white")
            segment.penup()
            segment.goto(position)
            self.segments.append(segment)

    def move(self):
        for seg_index in range(len(self.segments)-1, 0, -1):
            x_pos = self.segments[seg_index-1].xcor()
            y_pos = self.segments[seg_index-1].ycor()
            self.segments[seg_index].goto(x_pos, y_pos)
        self.segments[0].forward(MOVE_DISTANCE)