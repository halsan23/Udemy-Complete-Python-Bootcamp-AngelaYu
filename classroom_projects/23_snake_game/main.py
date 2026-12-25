'''
Snake Game project
badDoggy | 12/25/2026
----------------------------------------------------------------------------------
old Turtle documentation @ https://docs.python.org/3.3/library/turtle.html?highlight=turtle#
new Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
'''

#####################  Imports  #####################
from turtle import Turtle, Screen
import time
from snake import Snake


####################  Functions  ####################
def init_display():
    '''
    Display the game title and instructions on how to play the game.
    '''
    t.hideturtle()
    t.penup()

    t.pencolor("#efa148")
    t.goto(0, 250)
    t.write("The Snake Game", align="center", font=("Arial", 22, "bold"))
    t.pencolor("#e2e2e2")
    t.goto(0, 200)
    t.write('The object of the game is to "feed" your snake, by moving it to the little', align="center", font=("Arial", 14, "normal"))
    t.goto(0, 175)
    t.write('"food" dots that pop up. As you feed the snake, it will grow in length.', align="center", font=("Arial", 14, "normal"))
    t.pencolor("#19ae86")
    t.goto(0, 115)
    t.write("Move the snake using the arrow keys (Up, Down, Left, Right)", align="center", font=("Arial", 16, "normal"))
    t.pencolor("#e2e2e2")
    t.goto(0, 50)
    t.write('As the snake grows in length, you must avoid', align="center", font=("Arial", 14, "normal"))
    t.goto(0, 25)
    t.write('hitting the sides of the screen or the snake body.', align="center", font=("Arial", 14, "normal"))
    t.goto(0, -10)
    t.write('Your score increases every time the snake grows a new piece.', align="center", font=("Arial", 14, "normal"))
    t.goto(0, -50)
    t.write('Your final score will be displayed when the game ends.', align="center", font=("Arial", 14, "normal"))

    # key trap for the "Return" key
    # once pressed, call the game begin function
    SCREEN.onkey(game__begin, "Return")
    t.pencolor("#d9de78")
    t.goto(0, -125)
    t.write('Press [ENTER] to start the game', align="center", font=("Arial", 16, "normal"))

def game__begin():
    '''
    After the initial game instruction screen,
    \nClear the screen and begin the game.
    '''
    SCREEN.onkey(lambda: None, "Return")  # Ignore further presses
    t.clear()

    # turn off the SCREEN tracer for smoother animations
    # update the SCREEN below to see the updated SCREEN animations
    SCREEN.tracer(0)

    # create the snake object from our Snake class in snake.py
    snake = Snake()
    SCREEN.onkey(snake.up, "Up")
    SCREEN.onkey(snake.down, "Down")
    SCREEN.onkey(snake.left, "Left")
    SCREEN.onkey(snake.right, "Right")

    # run the game
    # while not GAME_OVER:
    for _ in range (1, 100):
        SCREEN.update()
        time.sleep(DISPLAY_REFRESH)
        snake.move_snake()


####################  Variables  ####################
DISPLAY_REFRESH = 0.1
GAME_OVER = False
t = Turtle()


################  Define the SCREEN  ################
SCREEN = Screen()
SCREEN.setup(width=810, height=710)
SCREEN.screensize(800, 700)
SCREEN.bgcolor("#1B1B1B")
SCREEN.title("Python Snake Game")

# listen for key presses
SCREEN.listen()

# display Title Screen and game instructions
init_display()




###################  End the app  ###################
SCREEN.exitonclick()
print("\n\n--  End of Line --\n")
