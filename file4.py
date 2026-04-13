from abc import ABC,abstractmethod
class bank(ABC):
    def __init__(self):
        self.__balance = 1000
    @abstractmethod
    def withdraw(self):
        pass
class atm(bank):
    def withdraw(self):
        print("withdraw from atm:400")
class online(bank):
    def withdraw(self):
        print("credited thru online:20")
a = atm()
a.withdraw()
b = online()
b.withdraw()