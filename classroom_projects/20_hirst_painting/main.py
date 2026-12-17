'''
The Hirst Painting Project
badDoggy | 12/16/2026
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

#####################  Imports  #####################
import subprocess
import os
import random
import turtle
import colorgram


####################  Functions  ####################
def clear_screen():
    """Clears the Screen"""
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True, check=False)


def get_colors(image, number):
    '''Extracts the specified number of colors (specified at function call)
    from the image in the root working directory.
    \nReturns a list of RGB colors'''

    rgb_color_list = []
    colors = colorgram.extract(image, number)

    print(
        f"Colorgram found {len(colors)} colors out of {number} colors requested.")

    for rgb in colors:
        color_tuple = rgb.rgb
        rgb_color_list.append(color_tuple)

    return rgb_color_list


def create_circle(colors_list):
    '''Picks a random color from the list that was generated from the get_colors function.
    \nDetermines the random size of this circle, and it's starting vertical position.
    \nReturns the circle color, circle size, and circle start position.'''

    this_color = random.choice(colors_list)

    # get circle diameter and vertical start point which determines how
    # much to move the cursor to keep the row centered vertically.
    circle_size = random.randint(MIN_CIRCLE_DIAMETER, MAX_CIRCLE_DIAMETER)
    vert_start = (MAX_CIRCLE_DIAMETER - circle_size) // 2

    return this_color, circle_size, vert_start


def move_up(up):
    '''Moves the cursor up to the vertical start position for the circle.
    \nThis is done to keep all the circles centered vertically, on the horizontal row.'''

    t.left(90)
    t.forward(up)
    t.right(90)


def reset_draw_position(reset):
    '''Moves the cursor to the bottom of the current horizontal row to "reset" for the next circle.'''

    t.right(90)
    t.forward(reset)
    t.left(90)


def next_row():
    '''Moves the cursor to the start of the next row.'''

    t.right(180)

    t.forward(CIRCLE_SPACING * num_cols)

    t.left(90)
    t.forward(CIRCLE_SPACING)
    t.left(90)


####################  Variables  ####################
IMAGE_PATH = (
    "C:\\GIT-repos\\Udemy-Complete-Python-Bootcamp-AngelaYu"
    "\\classroom_projects\\20_hirst_painting\\image.jpg"
)

# window background color
BG_COLOR = "#FFEFD6"

# spacing between circles and rows
CIRCLE_SPACING = 50

# input for number of rows and columns for the grid
while True:
    try:
        # clear the terminal screen
        clear_screen()
        print("Python Turtle Hirst Painting\n")

        rows_cols = int(input("How many rows/columns? (6 - 16) "))
        if 6 <= rows_cols <= 16:
            # Constants for grid configuration
            # ** THESE 2 VARIABLES MUST BE THE SAME
            num_rows = rows_cols
            num_cols = rows_cols
            print(f"\nTurtle drawing {rows_cols}x{rows_cols} grid:")
            break
        else:
            print("Invalid Input! - Outside acceptable range (6 - 16)")
            input("press any key to continue...\n")
    except ValueError:
        print("\nInvalid input! - Numbers only!")
        input("press any key to continue...\n")

# set window height/width
WINDOW_WIDTH = (num_rows * CIRCLE_SPACING) + (CIRCLE_SPACING * 2)
WINDOW_HEIGHT = (num_cols * CIRCLE_SPACING) + (CIRCLE_SPACING * 2)

# set the min/max size of the circles
MAX_CIRCLE_DIAMETER = 28
MIN_CIRCLE_DIAMETER = 12

# determine the top, left starting position in the window
START_X = - ((CIRCLE_SPACING * num_cols) / 2 + CIRCLE_SPACING / 2) + 75
START_Y = ((CIRCLE_SPACING * num_rows) / 2 - CIRCLE_SPACING / 2) - 30

# number of colors requested from image
REQUESTED_NUMBER_OF_COLORS = 100


################  Define the Screen  ################
SCREEN = turtle.Screen()
SCREEN.setup(width=WINDOW_WIDTH, height=WINDOW_HEIGHT)
SCREEN.screensize(WINDOW_WIDTH - 50, WINDOW_HEIGHT - 50)
SCREEN.colormode(255)  # set the color mode to RGB
SCREEN.bgcolor(BG_COLOR)
SCREEN.title("Python Turtle - Hirst Painting")


################  Define the Turtle  ################
t = turtle.Turtle()
t.speed("fastest")
t.hideturtle()


###################  Run the app  ###################
print("\n\nTurtle Turtle Draw ...\n")

# set the start position for drawing based on grid size and spacing
t.penup()
t.goto(START_X, START_Y)
# t.pendown()

# get the colors list
rgb_colors_list = get_colors(IMAGE_PATH, REQUESTED_NUMBER_OF_COLORS)

# draw the painting
for row in range(0, num_rows):
    for col in range(0, num_cols):

        # get the circle color, size, and vertical start position
        color, circle_diameter, circle_vertical_start = create_circle(
            rgb_colors_list)

        # set the circle color
        # t.pencolor(BG_COLOR)      # outline color
        t.fillcolor(color)     # fill color

        # move cursor up, to center the circle in the row
        move_up(circle_vertical_start)

        # draw the circle
        t.begin_fill()
        t.circle(circle_diameter / 2)
        t.end_fill()

        # move the cursor back to the start position
        reset_draw_position(circle_vertical_start)

        # move forward into position to draw the next circle
        t.forward(CIRCLE_SPACING)

    # reset the cursor to the next row
    next_row()

print("\n... Turtle Turtle Done\n")


# -----------------------------------------------------------------------
# enable screen control
SCREEN.exitonclick()


###################  End the app  ###################
print("\n\n--  End of Line --\n")
