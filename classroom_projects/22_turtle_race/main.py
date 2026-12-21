'''
The Turtle Race Project
badDoggy | 12/21/2026
----------------------------------------------------------------------------------
Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
'''

#####################  Imports  #####################
from turtle import Turtle, Screen
from random import randint


####################  Variables  ####################
colors = ["Purple", "Blue", "Green", "Yellow", "Orange", "Red"]
y_pos = [150, 100, 50, 0, -50, -100]
all_turtles = []
pick = ""
race_over = False
winner = ""
FINISH_LINE = 270


################  Define the screen  ################
screen = Screen()
screen.setup(width=710, height=510)
screen.screensize(700, 500)
screen.bgcolor("#DCDCDC")
screen.title("Python Turtle Race")


# set the title text and draw start and finish lines
t = Turtle()
t.speed(6)
t.hideturtle()
t.penup()
t.goto(0, 220)
t.write("Python  Turtle  Race", align="center", font=("Arial", 16, "bold"))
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


# define the turtle objects, add them to the all_turtles list
# and place them on the starting line
for index in range(0, 6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[index])
    all_turtles.append(new_turtle)
    new_turtle.penup()
    new_turtle.speed(4)
    new_turtle.goto(x=-300, y=y_pos[index])


###################  User Input  ###################
# user picks their choice to win
while pick not in colors:
    pick = screen.textinput("Choose a Winner", "Which color turtle will win the race?")
    if pick is None or pick.strip() == "":
        t.goto(0, -235)
        t.write("No selection made. Click window to exit...",
                align="center",
                font=("Arial", 13, "normal"))
        screen.exitonclick()

        print("\n\n--  End of Line --\n")
        exit()
    pick = pick.title()

# text display at the bottom of the window
t.goto(0, -235)
t.write(f"And they're off!  ...  Betting on {pick}!", align="center", font=("Arial", 13, "normal"))
t.hideturtle()


##################  Run the Race  ##################
while not race_over:
    for turtle in all_turtles:
        if turtle.xcor() > FINISH_LINE:  # if a turtle crosses the finish line
            race_over = True
            winner = turtle.color()[0]  # returns this turtle's assigned color
        else:
            turtle.forward(randint(0, 9))  # move each turtle forward a random amount


##############  Display Race Results  ##############
t.goto(0, -205)
if winner == pick:
    t.write(f"Your {winner} turtle wins!",
            align="center",
            font=("Arial", 14, "normal"))
else:
    t.write(f"{winner} Wins!  Your {pick} turtle lost!",
            align="center",
            font=("Arial", 14, "normal"))


###################  End the app  ###################
screen.exitonclick()
print("\n\n--  End of Line --\n")
