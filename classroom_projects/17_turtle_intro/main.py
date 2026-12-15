'''
Initial Turtle Intro
badDoggy | 12/09/2026
----------------------------------------------------------------------
Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
----------------------------------------------------------------------
default turtle screensize is
    - 50% monitor width
    - 75% monitor height
----------------------------------------------------------------------
After import turtle

    - SCREEN = turtle.Screen()  -  sets a variable for the screen
    - SCREEN.setup(width=800, height=600)  -  set YOUR screen size
    - SCREEN.setup(width=0.5, height=0.5)  -  set YOUR screen size to 1/2 monitor size
    - display the current window size:
        - print(
        f"Window size:, {SCREEN.window_width()}, x {SCREEN.window_height()}\n")

    - SCREEN.bgcolor("#fff6d4")  -  set a SCREEN background color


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


def draw_shape(num_sides):
    '''Draw each shape based on the number of sides passed in.'''
    my_turtle.pencolor(random_color())  # get a random color
    angle = 360 / num_sides  # get the angle for this shape
    # displays the calculated angle
    print(f"Angle for {num_sides} sides is {angle}°")

    # draw the current shape
    for _ in range(num_sides):
        my_turtle.forward(100)
        my_turtle.right(angle)


# define the turtle cursor
SCREEN = turtle.Screen()
SCREEN.colormode(255)  # set the color mode to RGB
my_turtle = turtle.Turtle()  # create a Turtle() object
my_turtle.shape("classic")  # sets the shape of the turtle cursor
my_turtle.pensize(3)  # sets the thickness of the lines

# -----------------------------------------------------------------------

# draw a square
# for x in range(1, 5):
#     my_turtle.forward(100)
#     my_turtle.right(90)

# -----------------------------------------------------------------------

# draw a dashed line
# for x in range(1, 11):
#     my_turtle.pendown()
#     my_turtle.forward(15)
#     my_turtle.penup()
#     my_turtle.forward(10)

# -----------------------------------------------------------------------

# draw a triangle, square, pentagon, hexagon, heptagon,octagon, nonagon, and a decagon.
# change color for each one.

start_position()
for sides in range(3, 11):
    draw_shape(sides)

# -----------------------------------------------------------------------

# enable screen control
SCREEN.exitonclick()


# End the app
print("\n\n--  End of Line --\n")
