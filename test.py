class PaymentMethod:
    def pay(self, amount):
        raise NotImplementedError("Subclass must implement pay()")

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

class UPI(PaymentMethod):

    def pay(self, amount):
        print("UPI Payment Successful")
        print("Amount:", amount)

    def describe(self):
        return "Payment through UPI"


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
