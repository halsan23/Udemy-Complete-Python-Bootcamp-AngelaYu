'''
create a snake class for use in main.py
badDoggy | 12/23/2026
'''
from turtle import Turtle
SNAKE_SEGMENT = 0.75  # turtle size & move amount
start_positions = [(0, 0), (-20 * SNAKE_SEGMENT, 0), (-40 * SNAKE_SEGMENT, 0)]

class Snake:
    '''Defines the initial snake.'''
    def __init__(self):
        self.snake_obj = []
        self.create_snake()

    def create_snake(self):
        '''Builds the initial snake.'''
        for position in start_positions:
            if position == (0, 0):
                temp_shape = Turtle(shape="triangle")
            else:
                temp_shape = Turtle(shape="square")

            temp_shape.color("#766336")
            temp_shape.shapesize(stretch_wid=SNAKE_SEGMENT, stretch_len=SNAKE_SEGMENT, outline=0)
            temp_shape.penup()
            temp_shape.goto(position)
            self.snake_obj.append(temp_shape)

    def move_snake(self):
        '''Moves the snake forward 15 paces.'''
        for snake_piece in range(len(self.snake_obj) - 1, 0, -1):
            new_x = self.snake_obj[snake_piece - 1].xcor()
            new_y = self.snake_obj[snake_piece - 1].ycor()
            self.snake_obj[snake_piece].goto(new_x, new_y)

        self.snake_obj[0].forward(20 * SNAKE_SEGMENT)
