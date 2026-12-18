'''
The Etch-A-Sketch Project
badDoggy | 12/19/2026
----------------------------------------------------------------------------------
Turtle documentation @ https://docs.python.org/3/library/turtle.html
Turtle colors @ https://cs111.wellesley.edu/reference/colors
'''

#####################  Imports  #####################
from turtle import Turtle, Screen


####################  Functions  ####################
def move():
    ''' Defines Turtle Movement'''
    if "Up" in held:
        t.forward(5)
    if "Down" in held:
        t.backward(5)
    if "Left" in held:
        t.left(5)
    if "Right" in held:
        t.right(5)
    screen.ontimer(move, 10)


def turtle_reset():
    '''Clears the screen and resets Turtle position to start over'''
    t.reset()
    t.penup()
    t.goto(0, -screen.window_height() / 2)
    t.write("       ETCH-A-SKETCH  -  Up / Left / Right Moves  -  Space clears the screen",
            align="center",
            font=("Arial", 13, "normal"))
    t.goto(0, 0)
    t.pendown()


####################  Variables  ####################
held = set()

################  Define the screen  ################
screen = Screen()
screen.setup(width=672, height=480)
screen.screensize(622, 430)
screen.bgcolor("#AFAFAF")
screen.title("Python Turtle - Etch-A-Sketch")


################  Define the Turtle  ################
t = Turtle()


###################  Run the app  ###################
turtle_reset()

# screen.onclick(t.goto)
# t.ondrag(t.goto)

for key in ("Up", "Down", "Left", "Right"):
    screen.onkeypress(lambda k=key: held.add(k), key)
    screen.onkeyrelease(lambda k=key: held.discard(k), key)


screen.onkeypress(key="space", fun=turtle_reset)


screen.listen()
move()
screen.exitonclick()
screen.mainloop()



###################  End the app  ###################
print("\n\n--  End of Line --\n")
