#this is clearly state method design patter, since the state changes, we create a concrete state class then the different states inhert it and each implement its own code
from abc import ABC,abstractmethod
class State(ABC):

    @abstractmethod
    def insert_coin(self,machine):
        pass