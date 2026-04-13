from abc import ABC,abstractmethod
class payment:
    @abstractmethod
    def pay(self):
        pass
class upi(payment):
    def pay(self):
        print("googlepay ,phonepay","etc")
class creditcard(upi):
    def pay(self):
        print("paid thru creditcard")
class debitcard(creditcard):
    def pay(self):
        print("paid thru debitcard")
u = upi()
u.pay()
c = creditcard()
c.pay()
d=debitcard()
d.pay()