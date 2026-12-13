'''
Turtle Random Walk
badDoggy | 12/13/2026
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
    '''Define a random color to draw each shape.'''
    return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))


def stop_loop(x, y):
    """Click to stop the drawing"""
    global end_app
    end_app = True
    print("Turtle Draw Terminated")


# define the screen modes
SCREEN = turtle.Screen()
SCREEN.setup(width=540, height=540)
SCREEN.screensize(500, 500)
SCREEN.colormode(255)  # set the color mode to RGB
SCREEN.title("Random Turtle Draw - Click the screen to stop.")

# define the turtle cursor
t = turtle.Turtle()  # create a Turtle() object
t.pensize(9)  # sets the thickness of the lines

direction = [0, 90, 180, 270]
end_app = False

SCREEN.onclick(stop_loop)

# -----------------------------------------------------------------------
# Debug Code
# print(t.position())

# Run the app
while not end_app:
    # check if turtle is within the drawing window
    if (-210 < t.xcor() < 240) and (-240 < t.ycor() < 210):
        # draw the next line
        t.color(random_color())
        t.right(random.choice(direction))
        t.forward(30)

    else:
        # if turtle is at the drawing edge, turnaround and move forward(30)
        t.right(180)
        t.forward(30)\
            # Debug Code
        # print("reached the edge")
        # print(t.position())
        # print()


# -----------------------------------------------------------------------
# enable screen control
SCREEN.exitonclick()


# End the app
print("\n\n--  End of Line --\n")
