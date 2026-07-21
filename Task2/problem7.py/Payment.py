#in my opinion i think this is a strategy design pattern, because we need to process payemtn depending on the chosen dateway to pay , so its the same process (paying) just different ways to do it
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def charge(self,amount):
        pass