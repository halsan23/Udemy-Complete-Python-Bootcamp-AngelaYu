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
    tmp = randint(0, 9)
    return tmp


####################  Variables  ####################
colors = ["Purple", "Blue", "Green", "Yellow", "Orange", "Red"]
y_pos = [150, 100, 50, 0, -50, -100]
all_turtles = []
pick = ""
race_over = False
winner = ""
endline = 285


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

for index in range(0, 6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[index])
    all_turtles.append(new_turtle)
    # new_turtle.hideturtle()
    new_turtle.penup()
    new_turtle.goto(x=-300, y=y_pos[index])


###################  User Input  ###################
while pick not in colors:
    pick = screen.textinput("Choose a Winner", "Which color turtle will win the race?")
    pick = (pick or "").title()


t.goto(0, -235)
t.write(f"Betting on {pick}!",
        align="center",
        font=("Arial", 13, "normal"))
t.hideturtle()


###################  Run the app  ###################
while not race_over:
    for turtle in all_turtles:
        if turtle.xcor() > endline:
            race_over = True
            winner = turtle.pencolor()
        else:
            turtle.forward(move_amt())


t.goto(0, -205)
if winner == pick:
    t.write(f"Your {winner} turtle wins!",
            align="center",
            font=("Arial", 14, "normal"))
else:
    t.write(f"{winner} Wins! Your {pick} turtle lost!",
            align="center",
            font=("Arial", 14, "normal"))


###################  End the app  ###################
screen.exitonclick()
screen.mainloop()
print("\n\n--  End of Line --\n")
