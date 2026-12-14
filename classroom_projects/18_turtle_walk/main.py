'''
Turtle Random Walk
badDoggy | 12/14/2026
---------------------------------------------------------------------
Have the turtle pick a random color,
pick a random direction (U/D/L/R),
and move forward(100)
---------------------------------------------------------------------
Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
'''

#############  Imports  #############
import random
import turtle


############  Functions  ############
def random_color():
    '''Return a random RGB color for the turtle's line color.'''
    return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))


def stop_loop(x, y):
    """Click to stop the drawing"""
    global end_app
    end_app = True
    print("Turtle Turtle Stop")


# define the screen modes
SCREEN = turtle.Screen()
SCREEN.setup(width=650, height=650)  # set the window size
SCREEN.screensize(630, 630)  # set the drawable area
SCREEN.colormode(255)  # set the color mode to RGB
SCREEN.title("Random Turtle Draw - Click the screen to stop.")

# define the turtle cursor
t = turtle.Turtle()  # create a Turtle() object
t.pensize(9)  # sets the thickness of the lines

directions = [0, 90, 180, 270]
end_app = False

# Get the screensize (returns (width, height))
screen_width, screen_height = SCREEN.screensize()
# Debug Code
# print(f"Screen Width = {screen_width}")
# print(f"Screen Height = {screen_height}")

half_width = (screen_width // 2) - 50
half_height = (screen_height // 2) - 50

SCREEN.onclick(stop_loop)

# -----------------------------------------------------------------------500/35

# Debug Code
# print(t.position())
# print(f"Half Width = {half_width}")
# print(f"Half Height = {half_height}")
# edge_count = 1

print("Turtle Turtle Draw\n")

# Run the app
while not end_app:
    # check if turtle is within the drawing window
    if (-half_width < t.xcor() < half_width) and (-half_height < t.ycor() < half_height):
        # draw the next line
        t.color(random_color())
        t.setheading(random.choice(directions))
        t.forward(35)

    else:
        t.right(180)
        t.forward(35)
        # Debug Code
        # print(f"reached the edge: {edge_count}")
        # edge_count += 1
        # print(f"{t.position()}\n")


# -----------------------------------------------------------------------
# enable screen control
SCREEN.exitonclick()


# End the app
print("\n\n--  End of Line --\n")
