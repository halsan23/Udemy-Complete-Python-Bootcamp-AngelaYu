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
t.pensize(8)  # sets the thickness of the lines

direction = [0, 90, 180, 270]
end_app = False

SCREEN.onclick(stop_loop)

# -----------------------------------------------------------------------
print(t.position())

while not end_app:
    print(t.position())
    if t.xcor() >= 210 or t.xcor() <= -210 or t.ycor() >= 210 or t.ycor() <= -210:
        t.right(180)
        print("reached the edge")

    t.color(random_color())
    t.right(random.choice(direction))
    t.forward(30)


# -----------------------------------------------------------------------
# enable screen control
SCREEN.exitonclick()


# End the app
print("\n\n--  End of Line --\n")
