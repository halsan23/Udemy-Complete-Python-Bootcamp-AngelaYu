'''
The Turtle Race Project
badDoggy | 12/19/2026
----------------------------------------------------------------------------------
Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
'''

#####################  Imports  #####################
from turtle import Turtle, Screen
from random import randint


####################  Functions  #####################
def window_reset(obj):
    '''Clears the screen and resets Turtle position to start over'''
    obj.reset()
    obj.hideturtle()
    obj.penup()
    obj.goto(0, 220)
    obj.write("Python  Turtle  Race",
            align="center",
            font=("Arial", 16, "bold"))

def move_amt():
    tmp = randint(1, 8)
    return tmp


####################  Variables  ####################
choices = ["purple", "blue", "green", "yellow", "orange", "red"]
pick = ""
race_over = False
winner = ""
endline = 287


################  Define the screen  ################
screen = Screen()
# screen.setworldcoordinates(0, 0, 672, 480)
screen.setup(width=710, height=510)
screen.screensize(700, 500)
screen.bgcolor("#AFAFAF")
screen.title("Python Turtle Race")


################  Define the Turtles  ################
t = Turtle()
window_reset(t)
t.goto(-280, 175)
t.setheading(270)
t.pendown()
t.forward(300)
t.penup()
t.goto(280, 175)
t.setheading(270)
t.pendown()
t.forward(300)
t.penup()

t_purple = Turtle(shape="turtle")
t_purple.hideturtle()
t_purple.color("purple")
t_purple.penup()
t_purple.goto(-300, 150)
t_purple.showturtle()

t_blue = Turtle(shape="turtle")
t_blue.hideturtle()
t_blue.color("blue")
t_blue.penup()
t_blue.goto(-300, 100)
t_blue.showturtle()

t_green = Turtle(shape="turtle")
t_green.hideturtle()
t_green.color("green")
t_green.penup()
t_green.goto(-300, 50)
t_green.showturtle()

t_yellow = Turtle(shape="turtle")
t_yellow.hideturtle()
t_yellow.color("yellow")
t_yellow.penup()
t_yellow.goto(-300, 0)
t_yellow.showturtle()

t_orange = Turtle(shape="turtle")
t_orange.hideturtle()
t_orange.color("orange")
t_orange.penup()
t_orange.goto(-300, -50)
t_orange.showturtle()

t_red = Turtle(shape="turtle")
t_red.hideturtle()
t_red.color("red")
t_red.penup()
t_red.goto(-300, -100)
t_red.showturtle()


###################  User Input  ###################
while pick not in choices:
    pick = screen.textinput("Choose a Winner", "Which color turtle will win the race?")
    pick = (pick or "").lower()


t.goto(0, -235)
t.write(f"Betting on {pick}!",
        align="center",
        font=("Arial", 13, "normal"))
t.hideturtle()


###################  Run the app  ###################
while not race_over:
    t_purple.forward(move_amt())
    t_blue.forward(move_amt())
    t_green.forward(move_amt())
    t_yellow.forward(move_amt())
    t_orange.forward(move_amt())
    t_red.forward(move_amt())

    if t_purple.xcor() > endline:
        race_over = True
        winner = "Purple"
    if t_blue.xcor() > endline:
        race_over = True
        winner = "Blue"
    if t_green.xcor() > endline:
        race_over = True
        winner = "Green"
    if t_yellow.xcor() > endline:
        race_over = True
        winner = "Yellow"
    if t_orange.xcor() > endline:
        race_over = True
        winner = "Orange"
    if t_red.xcor() > endline:
        race_over = True
        winner = "Red"


t.goto(0, -205)
t.write(f"{winner} Wins!",
        align="center",
        font=("Arial", 14, "normal"))



###################  End the app  ###################
screen.exitonclick()
screen.mainloop()
print("\n\n--  End of Line --\n")
