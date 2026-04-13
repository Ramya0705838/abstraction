from abc import ABC,abstractmethod
class employee(ABC):
    @abstractmethod
    def salary(self):
        pass
class developer(employee):
    def salary(self):
        print("salary:50000")
class manager(employee):
    def salary(self):
        print("salary:60000")
d=developer()
d.salary()
m=manager()
m.salary()