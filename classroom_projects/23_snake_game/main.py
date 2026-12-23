'''
Snake Game Project
badDoggy | 12/23/2026
----------------------------------------------------------------------------------
old Turtle documentation @ https://docs.python.org/3.3/library/turtle.html?highlight=turtle#
new Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
'''

#####################  Imports  #####################
from turtle import Screen
import time
from snake import Snake


####################  Variables  ####################
DISPLAY_REFRESH = 0.1
GAME_OVER = False


################  Define the SCREEN  ################
SCREEN = Screen()
SCREEN.setup(width=810, height=710)
SCREEN.screensize(800, 700)
SCREEN.bgcolor("#1B1B1B")
SCREEN.title("Python Snake Game")

# turn off the SCREEN tracer for smoother animations
# update the SCREEN below to see the updated SCREEN animations
SCREEN.tracer(0)

# create the snake object from our Snake class in snake.py
snake = Snake()


# run the game
# while not GAME_OVER:
for _ in range (1,26):
    SCREEN.update()
    time.sleep(DISPLAY_REFRESH)
    snake.move_snake()






###################  End the app  ###################
SCREEN.exitonclick()
print("\n\n--  End of Line --\n")
