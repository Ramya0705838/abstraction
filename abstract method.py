from abc import ABC,abstractmethod
class shape(ABC):
    @abstractmethod
    def start(self):
        pass
class circle(shape):
    def start(self):
        print("circle is round")
class square(circle):
    def start(self):
        print("square has four sides")
c = circle()
c.start()
s=square()
s.start()