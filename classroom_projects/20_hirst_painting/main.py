'''
The Hirst Painting Project
badDoggy | 12/15/2026
----------------------------------------------------------------------------------
A Hirst painting is a work by British artist Damien Hirst. His paintings include
several recognizable series, especially colorful Spot Paintings made from rows of
dots on a pale background.
----------------------------------------------------------------------------------
While we could generate random colors for our painting,
this project requires us to use a package called
colorgram @ https://pypi.org/project/colorgram.py/
that will allow us to extract colors from an image, which we will then use
to create our painting.
----------------------------------------------------------------------------------
to install colorgram : pip install colorgram.py
----------------------------------------------------------------------------------
Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
'''

################  Imports  ################
import random
import turtle
import colorgram


###############  Functions  ###############
def get_colors(image, number):
    '''Extracts the specified number of colors (specified at function call)
    from the image in the root working directory.
    \nReturns a list of RGB colors'''
    rgb_color_list = []
    colors = colorgram.extract(image, number)

    for rgb in colors:
        this_color = rgb.rgb
        rgb_color_list.append(this_color)

    return rgb_color_list


def create_circle(colors_list):
    '''Picks a random color from the list that was generated from the get_colors function.
    \nDetermines the random size of this circle, and it's starting vertical position.
    \nReturns the circle color, circle size, and circle start position.'''
    this_color = random.choice(colors_list)

    # get circle diameter and center point which determines how
    # much to move the cursor to keep the row centered vertically.
    circle_size = random.randint(MIN_CIRCLE_DIAMETER, MAX_CIRCLE_DIAMETER)
    vert_start = (MAX_CIRCLE_DIAMETER - circle_size) // 2

    return this_color, circle_size, vert_start


def move_up(up):
    '''Moves the cursor up to the vertical start position for the circle.
    \nThis is done to keep all the circles centered vertically, on the horizontal row.'''
    t.penup()
    t.left(90)
    t.forward(up)
    t.right(90)
    t.pendown()


def reset_draw_position(reset):
    '''Moves the cursor to the bottom of the current horizontal row to "reset" for the next circle.'''
    # move the cursor back to the start position
    t.penup()
    t.right(90)
    t.forward(reset)
    t.left(90)


def next_row():
    '''Moves the cursor to the start of the next row.'''
    t.penup()
    t.right(180)

    # t.forward(742)
    t.forward(CIRCLE_SPACING * NUM_COLS)

    t.left(90)
    t.forward(CIRCLE_SPACING)
    t.left(90)
    t.pendown()


###############  Variables  ###############
IMAGE_PATH = (
    "C:\\GIT-repos\\Udemy-Complete-Python-Bootcamp-AngelaYu"
    "\\classroom_projects\\20_hirst_painting\\image.jpg"
)

# spacing between circles and rows
CIRCLE_SPACING = 53

# Constants for grid configuration
NUM_ROWS = 14  # Number of rows in the grid
NUM_COLS = 14  # Number of columns in the grid

# set the min/max size of the circles
MAX_CIRCLE_DIAMETER = 24
MIN_CIRCLE_DIAMETER = 5

# determine the top, left starting position in the window
START_X = - ((CIRCLE_SPACING * NUM_COLS) / 2 + CIRCLE_SPACING / 2) + 75
START_Y = ((CIRCLE_SPACING * NUM_ROWS) / 2 - CIRCLE_SPACING / 2) - 35


###########  Define the Screen  ###########
SCREEN = turtle.Screen()
SCREEN.setup(width=800, height=775)
SCREEN.screensize(750, 725)
SCREEN.colormode(255)  # set the color mode to RGB
SCREEN.bgcolor("#fff8e0")
SCREEN.title("Python Turtle - Hirst Painting")


###########  Define the Turtle  ###########
t = turtle.Turtle()
t.speed("fastest")
t.hideturtle()

# ------------------------------------------------------------------------

# Run the app
print("\nTurtle Turtle Draw\n")

# set the start position for drawing based on grid size and spacing
t.penup()
t.goto(START_X, START_Y)
t.pendown()

# get the colors list
rgb_colors_list = get_colors(IMAGE_PATH, 50)

for row in range(0, NUM_ROWS):
    for col in range(0, NUM_COLS):
        # get the circle color, size, and vertical start position
        color, circle_diameter, circle_vertical_start = create_circle(
            rgb_colors_list)

        # set the circle color
        t.pencolor(color)      # outline color
        t.fillcolor(color)     # fill color

        # move up to center the circle in the row
        move_up(circle_vertical_start)

        # draw the circle
        t.begin_fill()
        # t.circle(circle_diameter)
        t.circle(circle_diameter / 2)
        t.end_fill()

        # move the cursor back to the start position
        reset_draw_position(circle_vertical_start)

        # move forward into position to draw the next circle
        t.forward(CIRCLE_SPACING)
        t.pendown()

    # reset the cursor to the next row
    next_row()

print()
print("Turtle Turtle Done\n")


# -----------------------------------------------------------------------
# enable screen control
SCREEN.exitonclick()


# End the app
print("\n\n--  End of Line --\n")
