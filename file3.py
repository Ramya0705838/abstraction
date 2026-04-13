from abc import ABC,abstractmethod
class appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass
class fan(appliance):
    def turn_on(self):
        print("fan is rotating")
class ac(appliance):
    def turn_on(self):
        print("ac is cooling")
class washingmachine(appliance):
    def turn_on(self):
        print("washing clothes")
f=fan()
f.turn_on()
a=ac()
a.turn_on()
w=washingmachine()
w.turn_on()