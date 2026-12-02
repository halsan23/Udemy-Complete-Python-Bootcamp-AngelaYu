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


def main_menu():
    """Build and Display the Main Menu"""
    # get menu items
    items = menu.get_items().split("/")
    drinks = [
        found_drink
        for item in items
        if (found_drink := menu.find_drink(item)) is not None
    ]

    # build the table
    menu_table = PrettyTable()
    menu_table.padding_width = 3
    menu_table.title = "Mrs.  Coffee"
    menu_table.add_column("Coffee", [drink.name.capitalize() for drink in drinks])
    menu_table.add_column("Price", [f"${drink.cost:.2f}" for drink in drinks])
    print(menu_table)


def report():
    """Build and Display the Ingredients Report"""
    clear_screen()
    # get resource and money values
    water, milk, coffee = coffee_maker.report()
    money = money_machine.report()

    # # build the table
    reports_table = PrettyTable()
    reports_table.padding_width = 4
    reports_table.title = "Ingredients Report"
    reports_table.field_names = ["Ingredient", "Amount"]
    reports_table.add_row([water[0], water[1]])
    reports_table.add_row([milk[0], milk[1]])
    reports_table.add_row([coffee[0], coffee[1]])
    reports_table.add_row([money[0], money[1]])
    print(reports_table)
    input("\npress any key to continue... ")


while is_on:
    clear_screen()
    main_menu()
    choice = input("\nWhich coffee would you like? ").lower()

    # turn the coffee machine off (end the app)
    if choice == "off":
        is_on = False

    # view the available ingredients report
    elif choice in ("report", "reports"):
        report()

    else:
        # find the drink ordered
        if not (drink := menu.find_drink(choice)):
            print("Sorry that item is not available.")
        else:
            # are there enough resources to make the coffee
            if coffee_maker.is_resource_sufficient(drink):

                # Process user payment
                if not money_machine.make_payment(drink.cost):
                    print("Sorry, that's not enough money. Money refunded.")

                # make the coffee
                else:
                    coffee_maker.make_coffee(drink)

        input("\npress any key to continue... ")

# End the app
print("\n\nThank you for using Mrs. Coffee :)")
print("\n--  End of Line --\n")
