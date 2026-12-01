"""
OOP Coffee Machine Project

Author: badDoggy
Date: 12/01/2026
"""

# ##########  Imports  ##############
import subprocess
import os
from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
from prettytable import PrettyTable

# ##########  Objects  ##############
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()
menu = Menu()

# #########  Variables  #############
is_on = True


# #########  Functions  #############
# clear screen
def clear_screen():
    """Clears the Screen"""
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True, check=False)


def reports():
    # clear_screen()
    coffee_maker.report()
    money_machine.report()
    input("\npress any key to continue... ")


while is_on:
    # clear_screen()
    options = menu.get_items()
    choice = input(f"Which coffee would you like? ({options})? ").lower()
    if choice == "off":
        is_on = False

    elif choice == "reports":
        reports()

    else:
        drink = menu.find_drink(choice)

        if coffee_maker.is_resource_sufficient(drink):

        # is_on = False


# End the app
print("\n\nThank you for using Mrs. Coffee :)")
print("\n\n--  End of Line --\n")
