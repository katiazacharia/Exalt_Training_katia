from abc import ABC, abstractmethod

class OrderHandler(ABC):

    @abstractmethod
    def process_order(self,order):
        pass    