from abc import ABC,abstractmethod
class order(ABC):
    @abstractmethod
    def place_order(self):
        pass
class amazon(order):
    def place_order(self):
        print("dresses ordered thru amazon:2000")
class flipkart(order):
    def place_order(self):
        print("dresses ordered thru flipkart:3000 ")
a = amazon()
a.place_order()
b = flipkart()
b.place_order()