from Payment import Payment
from StripePayment import StripePayment
from LocalBankPayment import LocalBankPayment
from PayPalPayment import PayPalPayment
class Checkout:
    def __init__(self,Payment):
        self.Payment=Payment
    
    def process_payment(self,amount):
        self.Payment.charge(amount)

def main():
    c1 =Checkout(StripePayment())
    c1.process_payment(100)   
    
    c2 =Checkout(PayPalPayment())
    c2.process_payment(820)  
    
    c3 =Checkout(LocalBankPayment())
    c3.process_payment(350)  


if __name__=="__main__":
    main()