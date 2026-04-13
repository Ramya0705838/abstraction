from abc import ABC,abstractmethod
class notification(ABC):
    @abstractmethod
    def send(self):
        pass
class email(notification):
    def send(self):
        print("send thru email")
class sms(notification):
    def send(self):
        print("i got msg ")
class whatsapp(notification):
    def send(self):
        print("msg in whatsapp")
a = email()
a.send()
b = sms()
b.send()
c=whatsapp()
c.send()
