from Payment import Payment

class LocalBankPayment(Payment):
    def charge(self,amount):
        print(f"charging {amount} with LocalBank")