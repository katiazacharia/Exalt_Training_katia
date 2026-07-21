from abc import ABC,abstractmethod
class Mediator(ABC):

    @abstractmethod
    def broadcast(self,message,user):
        pass