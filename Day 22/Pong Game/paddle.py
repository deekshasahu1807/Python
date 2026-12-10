from turtle import Turtle

MOVE_DISTANCE = 20

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()

        self.penup()
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.goto(position)

    def up(self):
        new_y = self.ycor()
        if new_y < 230:
            self.goto(self.xcor(), new_y + MOVE_DISTANCE)

    def down(self):
        new_y = self.ycor()
        if new_y > -220:
            self.goto(self.xcor(), new_y - MOVE_DISTANCE)