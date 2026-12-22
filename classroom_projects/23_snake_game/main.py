'''
Snake Game Project
badDoggy | 12/22/2026
----------------------------------------------------------------------------------
Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
'''

#####################  Imports  #####################
from turtle import Turtle, Screen


####################  Variables  ####################
snake_obj = []
start_positions = [(0, 0), (-20, 0), (-40, 0)]


################  Define the screen  ################
screen = Screen()
screen.setup(width=810, height=710)
screen.screensize(800, 700)
screen.bgcolor("#303030")
screen.title("Python Snake Game")


# build the initial snake
for position in start_positions:
    if position == (0, 0):
        temp_shape = Turtle(shape="triangle")
    else:
        temp_shape = Turtle(shape="square")

    temp_shape.color("#d7d7d7")
    snake_obj.append(temp_shape)
    temp_shape.penup()
    temp_shape.goto(position)

for snake_piece in snake_obj:
    snake_piece.forward(0)





###################  End the app  ###################
screen.exitonclick()
print("\n\n--  End of Line --\n")
