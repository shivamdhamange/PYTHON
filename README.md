# Base Class
class PaymentMethod:

    def pay(self, amount):
        raise NotImplementedError("Subclass must implement pay()")


# Child Class 1
class CreditCard(PaymentMethod):

    def pay(self, amount):
        fee = amount * 0.02
        total = amount + fee

        print("Credit Card Payment")
        print("Amount:", amount)
        print("Fee:", fee)
        print("Total Payment:", total)

    def describe(self):
        return "Payment through Credit Card"


# Child Class 2
class UPI(PaymentMethod):

    def pay(self, amount):
        print("UPI Payment Successful")
        print("Amount:", amount)

    def describe(self):
        return "Payment through UPI"


# Child Class 3
class Wallet(PaymentMethod):

    def __init__(self, balance):
        self.balance = balance

    def pay(self, amount):

        if amount > self.balance:
            print("Wallet balance is low")

        else:
            self.balance -= amount

            print("Wallet Payment Successful")
            print("Amount:", amount)
            print("Remaining Balance:", self.balance)

    def describe(self):
        return "Payment through Wallet"


# Order Class
class Order:

    def __init__(self):
        self.items = []

    def add_item(self, price):
        self.items.append(price)

    def total(self):
        return sum(self.items)


# Checkout Function
def checkout(order, method):

    amount = order.total()

    print("\nOrder Total:", amount)
    print(method.describe())

    method.pay(amount)


# Creating Order
order = Order()

order.add_item(500)
order.add_item(300)
order.add_item(200)


# Creating Payment Objects
card = CreditCard()
upi = UPI()
wallet = Wallet(1500)


# Checkout using different methods
checkout(order, card)

checkout(order, upi)

checkout(order, wallet)