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

#############  Imports  #############
import random
import turtle
import colorgram


############  Functions  ############
def get_colors(number):
    '''Extracts the specified number of colors (specified at function call)
    from the image in the root working directory.
    \nReturns a list of RGB colors'''
    colors = colorgram.extract(
        "C:\\GIT-repos\\Udemy-Complete-Python-Bootcamp-AngelaYu\\classroom_projects\\20_hirst_painting\\image.jpg", number)

    rgb_colors_list = []

    for this_color in colors:
        rgb_colors_list.append(tuple(this_color.rgb))
    return rgb_colors_list


def create_circle():
    '''Picks a random color from the list that was generated from the get_colors function.
    \nDetermines the random size of this circle, and it's starting vertical position.
    \nReturns the circle color, circle size, and circle start position.'''
    this_color = random.choice(rgb_colors)

    # get circle diameter and center point which determines how
    # much to move the cursor to keep the row centered vertically.
    diameter = random.randint(5, 15)
    vert_start = 15 - diameter

    return this_color, diameter, vert_start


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
    t.forward(742)
    t.left(90)
    t.forward(53)
    t.left(90)
    t.pendown()


# define the screen modes
SCREEN = turtle.Screen()
SCREEN.setup(width=800, height=775)
SCREEN.screensize(750, 725)
SCREEN.colormode(255)  # set the color mode to RGB
SCREEN.bgcolor("#fff8e0")
SCREEN.title("Python Turtle - Hirst Painting")


# define the Turtle cursor
t = turtle.Turtle()
t.speed("fastest")  # set the turtle movement speed


# set the start position for drawing
t.hideturtle()
t.penup()
t.goto(-(SCREEN.window_width()/2) + 75, (SCREEN.window_height()/2) - 75)
t.pendown()

# ------------------------------------------------------------------------

# Run the app
print("\nTurtle Turtle Draw\n")
rgb_colors = get_colors(30)

for rows in range(0, 14):
    for num in range(0, 14):

        # get the circle color, diameter, and vertical start position
        color, circle_diameter, circle_vertical_start = create_circle()

        # set the circle color
        t.color(color, color)  # outline, fill

        # move up to center the circle in the row
        move_up(circle_vertical_start)

        # draw the circle
        t.begin_fill()
        t.circle(circle_diameter)
        t.end_fill()

        # move the cursor back to the start position
        reset_draw_position(circle_vertical_start)

        # move forward into position to draw the next circle
        t.forward(53)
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
