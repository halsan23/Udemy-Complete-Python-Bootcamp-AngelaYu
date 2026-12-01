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
    drinks = [drink for item in items if (drink := menu.find_drink(item)) is not None]

    # build the table
    menu_table = PrettyTable()
    menu_table.padding_width = 3
    menu_table.title = "Mrs.  Coffee"
    menu_table.add_column("Coffee", [drink.name.capitalize() for drink in drinks])
    menu_table.add_column("Price", [f"${drink.cost:.2f}" for drink in drinks])
    print(menu_table)


def report():
    """Build and Display the Ingredients Report"""
    # get menu items
    water, milk, coffee = CoffeeMaker().report()
    money = MoneyMachine().report()

    # build the table
    reports_table = PrettyTable()
    reports_table.padding_width = 4
    reports_table.title = "Ingredients Report"
    reports_table.field_names = ["Ingredient", "Amount"]
    reports_table.add_row(water)
    reports_table.add_row(milk)
    reports_table.add_row(coffee)
    reports_table.add_row(money)
    print(reports_table)


def process_payment(coffee):
    """Allows user to input a payment amount.
    \nProcesses the payment
    """
    if coffee.name == "espresso":
        text = "An"
    else:
        text = "A"
    print(f"\n{text} {coffee.name.capitalize()} costs ${coffee.cost:.2f}.\n")

    return MoneyMachine().make_payment(coffee.cost)


# #########  Variables  ##############
choice = None
power_on = True


while power_on:
    # Main Menu - user selects a coffee
    # "report" to generate an ingredients report
    # "off" to end th app
    while not choice:
        clear_screen()
        main_menu()
        choice = input("\nSelect your coffee: ").lower()
        if choice == "off":
            power_on = False
        elif choice == "report":
            clear_screen()
            report()
            input("\npress any key to continue...")
            choice = None
        else:
            item = Menu().find_drink(choice)
            if item is None:
                choice = None
                print("Sorry that item is not available.")
                input("\npress any key to continue...")
            else:
                if not CoffeeMaker().is_resource_sufficient(item):
                    choice = None
                    input("\npress any key to continue...")
                else:
                    if not process_payment(item):
                        print(
                            f"\nNot enough money added to pay for the {item.name.capitalize()}."
                        )
                        print("Money Refunded...")
                    else:
                        CoffeeMaker().make_coffee(item)

                    input("\npress any key to continue...")
                    choice = None


print("\nThank you for using Mrs. Coffee :)")


# End the app
print("\n\n--  End of Line --\n")
