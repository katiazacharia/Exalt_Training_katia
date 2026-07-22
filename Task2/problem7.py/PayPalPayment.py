from Payment import Payment

class PayPalPayment(Payment):
    def charge(self,amount):
        print(f"charging {amount} with paypal")