from Payment import Payment

class StripePayment(Payment):
    def charge(self,amount):
        print(f"charging {amount} with Stripe")