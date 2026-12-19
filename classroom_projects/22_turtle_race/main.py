'''
The Turtle Race Project
badDoggy | 12/19/2026
----------------------------------------------------------------------------------
Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
'''

#####################  Imports  #####################
from turtle import Turtle, Screen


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


####################  Variables  ####################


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

t_purple = Turtle(shape="turtle")
t_purple.color("purple")
t_purple.hideturtle()
t_purple.penup()
t_purple.goto(-300, 175)
t_purple.showturtle()

t_blue = Turtle()
t_blue.hideturtle()

t_green = Turtle()
t_green.hideturtle()

t_yellow = Turtle()
t_yellow.hideturtle()

t_brown = Turtle()
t_brown.hideturtle()

t_red = Turtle()
t_red.hideturtle()




name = screen.textinput("Choose a Winner", "Which turtle will win the race? Pick a color")


if name is not None:
    t.goto(0, -235)
    t.write(f"Betting on {name}!",
            align="center",
            font=("Arial", 13, "normal"))
t.hideturtle()


###################  Run the app  ###################





###################  End the app  ###################
screen.exitonclick()
screen.mainloop()
print("\n\n--  End of Line --\n")
