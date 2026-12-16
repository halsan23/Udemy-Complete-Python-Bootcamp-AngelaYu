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
import colorgram
import random
import turtle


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


# define the screen modes
SCREEN = turtle.Screen()
SCREEN.setup(width=800, height=800)
SCREEN.screensize(750, 750)
SCREEN.bgcolor("#fff6d4")

# define the Turtle cursor
t = turtle.Turtle()

# set the start position for drawing
t.penup()
t.goto(-(SCREEN.window_width()/2) + 75, (SCREEN.window_height()/2) - 75)
t.pendown()

# ------------------------------------------------------------------------

# Run the app
print("\nTurtle Turtle Draw\n")

rgb_colors = get_colors(30)
print(random.choice(rgb_colors))

print()
print("Turtle Turtle Done\n")


# -----------------------------------------------------------------------
# enable screen control
SCREEN.exitonclick()


# End the app
print("\n\n--  End of Line --\n")
