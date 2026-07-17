from turtle import Turtle, Screen
import time

screen = Screen()
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.title("Snake Game")
screen.tracer(0)

starting_position = [0, -20, -40]
segments = []

for position in starting_position:
    segment = Turtle(shape="square")
    segment.color("white")
    segment.penup()
    segment.goto(position, 0)
    segments.append(segment)


while True:
    screen.update()
    time.sleep(0.1)
    for seg_index in range(len(segments)-1, 0, -1):
        x_pos = segments[seg_index-1].xcor()
        y_pos = segments[seg_index-1].ycor()
        segments[seg_index].goto(x_pos, y_pos)

    segments[0].forward(20)



















screen.exitonclick()