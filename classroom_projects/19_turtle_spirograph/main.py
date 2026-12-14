'''
Turtle Spirograph
badDoggy | 12/14/2026
--------------------------------------------------------------------------
Have the turtle pick a random color and draw a 100px circle.
Rotate the draw heading and repeat until we get back to the start.
--------------------------------------------------------------------------
Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
'''

#############  Imports  #############
import random
import turtle


############  Functions  ############
def random_color():
    '''Return a random RGB color for the turtle's line color.'''
    # Since we have a white background, prevent colors that are
    # too white by limiting the color number to a max of 230
    return (random.randint(0, 230), random.randint(0, 230), random.randint(0, 230))


def draw_spirograph(gap):
    '''Draws the spirograph based on the size of the gap'''
    for _ in range(0, 360, gap):
        t.color(random_color())
        t.circle(100)
        t.seth(t.heading() + gap + 180)


# define the screen modes
SCREEN = turtle.Screen()
SCREEN.setup(width=650, height=650)  # set the window size
SCREEN.screensize(630, 630)  # set the drawable area
SCREEN.colormode(255)  # set the color mode to RGB
SCREEN.title("Turtle Spirograph")

# define the turtle cursor
t = turtle.Turtle()  # create a Turtle() object
t.pensize(2)  # sets the thickness of the lines
t.speed("fastest")  # set the turtle movement speed
t.hideturtle()

# ------------------------------------------------------------------------

# Run the app
print("Turtle Turtle Draw\n")

draw_spirograph(10)  # set the gap between circles

print("Turtle Turtle Done\n")


# -----------------------------------------------------------------------
# enable screen control
SCREEN.exitonclick()


# End the app
print("\n\n--  End of Line --\n")
