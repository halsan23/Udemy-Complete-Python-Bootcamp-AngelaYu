'''
create a snake class for use in main.py
badDoggy | 12/24/2026
'''

#####################  Imports  #####################
from turtle import Turtle

####################  Variables  ####################
SNAKE_SEGMENT = 0.75  # turtle size & move amount
start_positions = [(0, 0), (-17 * SNAKE_SEGMENT, 0), (-38 * SNAKE_SEGMENT, 0)]
SNAKE_COLOR = "#ABA28B"
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0


############  Define the Snake() Class  #############
class Snake:
    '''Defines the initial snake.'''
    def __init__(self):
        self.snake_obj = []
        self.create_snake()
        self.head = self.snake_obj[0]

    def create_snake(self):
        '''Builds the initial snake.'''
        for position in start_positions:
            if position == (0, 0):
                temp_shape = Turtle(shape="triangle")
            else:
                temp_shape = Turtle(shape="square")

            temp_shape.color(SNAKE_COLOR)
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

        self.head.forward(17 * SNAKE_SEGMENT)


    def up(self):
        '''Turn the snake direction Up (90°)'''
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        '''Turn the snake direction Down (270°)'''
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        '''Turn the snake direction Left (180°)'''
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        '''Turn the snake direction Right (0°)'''
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
