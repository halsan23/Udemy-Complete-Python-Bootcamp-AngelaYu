'''
Turtle Random Walk
badDoggy | 12/14/2026
--------------------------------------------------------------------------
Have the turtle pick a random color,
pick a random direction (U/D/L/R),
and move forward(35)
Turtle will draw 250 lines (as determined by the TURTLE_STOP assignment)
unless the user clicks the screen, which will terminate the turtle draw.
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


def stop_loop(x, y):
    """Click to stop the drawing"""
    global turtle_count
    turtle_count = 250
    print("Turtle Draw Terminated\n")


# define the screen modes
SCREEN = turtle.Screen()
SCREEN.setup(width=650, height=650)  # set the window size
SCREEN.screensize(630, 630)  # set the drawable area
SCREEN.colormode(255)  # set the color mode to RGB
SCREEN.title("Random Turtle Draw - Click the screen to stop.")

# define the turtle cursor
t = turtle.Turtle()  # create a Turtle() object
t.shape("arrow")  # sets the cursor shape
t.pensize(9)  # sets the thickness of the lines
t.speed(3)  # set the turtle movement speed

directions = [0, 90, 180, 270]
turtle_count = 0
TURTLE_STOP = 250

# Get the screensize (returns (width, height))
screen_width, screen_height = SCREEN.screensize()
half_width = (screen_width // 2) - 50
half_height = (screen_height // 2) - 50

SCREEN.onclick(stop_loop)

# ------------------------------------------------------------------------

print("Turtle Turtle Draw\n")

# Run the app
while turtle_count <= TURTLE_STOP:
    # check if turtle is within the drawing window
    if (-half_width < t.xcor() < half_width) and (-half_height < t.ycor() < half_height):
        # draw the next line
        t.color(random_color())
        t.setheading(random.choice(directions))
        t.forward(35)
        turtle_count += 1
        if turtle_count > 250:
            print("Turtle Turtle Finished")

    else:
        # turn around and go back
        t.right(180)
        t.forward(35)


# -----------------------------------------------------------------------
# enable screen control
SCREEN.exitonclick()


# End the app
print("\n\n--  End of Line --\n")
