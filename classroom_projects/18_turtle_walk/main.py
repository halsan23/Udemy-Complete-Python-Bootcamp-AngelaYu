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
# def start_position():
#     '''Set the Turtle start position to draw the shapes.'''
#     t.penup()
#     t.goto(100, 100)
#     t.pendown()


def random_color():
    '''Define a random color to draw each shape.'''
    return (randint(0, 255), randint(0, 255), randint(0, 255))


# define the turtle cursor
SCREEN = turtle.Screen()
SCREEN.setup(width=500, height=500)
SCREEN.colormode(255)  # set the color mode to RGB
t = turtle.Turtle()  # create a Turtle() object
t.shape("classic")  # sets the shape of the turtle cursor
t.pensize(4)  # sets the thickness of the lines

t.penup()
t.goto(-240, 240)
t.pendown()

# -----------------------------------------------------------------------


def at_edge():
    x, y = t.xcor(), t.ycor()
    margin = 0  # allow room for the turtle shape and window border

    return (
        x <= -250 + margin or x >= 250 - margin
        or y <= -250 + margin or y >= 250 - margin
    )

# print(t.position())


for _ in range(250):
    t.forward(10)
    if at_edge():
        print("Reached the edge")
        break


# -----------------------------------------------------------------------
# enable screen control
SCREEN.exitonclick()


# End the app
print("\n\n--  End of Line --\n")
