'''
Initial Turtle Intro
badDoggy | 12/09/2026
-----------------------
Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
'''


from random import randint
import turtle


# define the turtle cursor
SCREEN = turtle.Screen()
SCREEN.colormode(255)
my_turtle = turtle.Turtle()
my_turtle.shape("classic")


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

# draw a triangle, square, pentagon, hexagon, heptagon,
# octagon, nonagon, and a decagon. change color for each one.
# Start with 3 sides (triangle) and increment up to 10 sides (decagon)
sides = 3
my_turtle.pensize(3)  # sets the thickness of the lines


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


start_position()

for x in range(0, 8):
    my_turtle.pencolor(random_color())  # get a random color
    angle = 360 / sides  # get the angle for this shape

    # displays the calculated angle
    print(f"Angle for {sides} sides is {angle}°")

    # draw the current shape
    for _ in range(sides):
        my_turtle.forward(100)
        my_turtle.right(angle)

    sides += 1  # increment the number of sides

# -----------------------------------------------------------------------


# enable screen control
SCREEN.exitonclick()


# End the app
print("\n\n--  End of Line --\n")
