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


# #########  Functions  #############
# clear screen
def clear_screen():
    """Clears the Screen"""
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True, check=False)


# Main Menu
def main_menu():
    """Build and Display the Main Menu"""
    # get menu items
    menu = Menu()
    items = menu.get_items().split("/")
    items.pop(-1)
    items = [item.capitalize() for item in items]

    # build the table
    table = PrettyTable()
    table.add_column("Mrs.  Coffee", items)
    print(table)


# #########  Variables  ##############
choice = None
power_on = True


while power_on:
    # Main Menu - user selects a coffee
    # "report" to generate a ingredients report
    # "off" to end th app
    while not choice:
        clear_screen()
        main_menu()
        choice = input("Select your coffee: ").lower()
        if choice == "off":
            power_on = False
        elif choice == "report":
            print()
            CoffeeMaker().report()
            MoneyMachine().report()
            input("\npress any key to continue...")
            choice = None
        else:
            item = Menu().find_drink(choice)
            if item is None:
                choice = None
                input("\npress any key to continue...")
            else:
                if not CoffeeMaker().is_resource_sufficient(item):
                    choice = None
                    input("\npress any key to continue...")
                else:
                    print(f"Make a {item.name}, no problem")
                power_on = False


print("\nThank you for using Mrs. Coffee :)")


# End the app
print("\n\n--  End of Line --\n")
