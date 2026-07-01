class Payment:
    def pay(self):
        print("Payment process")

class UPI(Payment):
    def pay(self):
        print("Payment using UPI")

class CreditCard(Payment):
    def pay(self):
        print("Payment using Credit Card")


p = Payment()
u = UPI()
c = CreditCard()

p.pay()
u.pay()
c.pay()