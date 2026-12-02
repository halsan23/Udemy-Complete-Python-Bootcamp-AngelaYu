"""Manage payments and track the coffee machine's profits."""


class MoneyMachine:
    """Collect coin payments and provide change."""

    CURRENCY = "$"

    COIN_VALUES = {"quarters": 0.25, "dimes": 0.10, "nickels": 0.05, "pennies": 0.01}

    def __init__(self):
        self.profit = 0
        self.money_received = 0

    def report(self):
        """Prints the current profit"""
        money = ["Money", f"{self.CURRENCY}{self.profit:.2f}"]
        return money

    def process_coins(self):
        """Returns the total calculated from coins inserted."""
        self.money_received = 0
        total = 0
        for coin, value in self.COIN_VALUES.items():
            while True:
                try:
                    count = int(input(f"How many {coin}?: "))
                    if count < 0:
                        print("Please enter a non-negative number.")
                        continue
                    break
                except ValueError:
                    print("Invalid input. Please enter a whole number.")
            total += count * value
        self.money_received = total
        return total

    def make_payment(self, cost):
        """Returns True when payment is accepted, or False if insufficient."""
        self.process_coins()
        if self.money_received >= cost:
            change = round(self.money_received - cost, 2)
            print(f"\nHere is {self.CURRENCY}{change:.2f} in change.")
            self.profit += cost
            self.money_received = 0
            return True
        # else:
        #     self.money_received = 0
        #     return False
        self.money_received = 0
        return False
