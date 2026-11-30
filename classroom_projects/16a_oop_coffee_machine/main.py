"""
OOP Coffee Machine Project

Author: badDoggy
Date: 11/29/2026
"""

# ##########  Imports  ##############
import subprocess
import os
from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
from prettytable import PrettyTable


# clear screen
def clear_screen():
    """Clears the Screen"""
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True, check=False)


# get menu items
menu = Menu()
items = menu.get_items().split("/")
items.pop(-1)
items = [item.capitalize() for item in items]


# build the table
table = PrettyTable()
table.add_column("Mrs.  Coffee", items)
table.align = "l"

print(table)


# End the app
print("\n\n--  End of Line --\n")
