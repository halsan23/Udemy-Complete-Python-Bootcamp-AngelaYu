'''
Turtle Random Walk
badDoggy | 12/11/2026
---------------------------------------------------------------------
Have the turtle pick a random color,
pick a random direction (U/D/L/R),
and move forward(100)
---------------------------------------------------------------------
Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
'''

#############  Imports  #############
from random import randint
import turtle


############  Functions  ############
def start_position():
    '''Set the Turtle start position to draw the shapes.'''
    my_turtle.penup()
    my_turtle.left(90)
    my_turtle.forward(150)
    my_turtle.left(90)
    my_turtle.forward(50)
    my_turtle.right(180)
    my_turtle.pendown()


def random_color():
    '''Define a random color to draw each shape.'''
    return (randint(0, 255), randint(0, 255), randint(0, 255))


# define the turtle cursor
SCREEN = turtle.Screen()
SCREEN.colormode(255)  # set the color mode to RGB
my_turtle = turtle.Turtle()  # create a Turtle() object
my_turtle.shape("classic")  # sets the shape of the turtle cursor
my_turtle.pensize(4)  # sets the thickness of the lines

# -----------------------------------------------------------------------


# start_position()


# -----------------------------------------------------------------------

# enable screen control
SCREEN.exitonclick()


# End the app
print("\n\n--  End of Line --\n")
