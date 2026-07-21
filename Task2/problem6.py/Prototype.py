#this problem is clearly a prototype design patter, because we cretae(clone) new objects by cloning existing ones

from abc import ABC, abstractmethod
import copy 

class Prototype(ABC):
    @abstractmethod
    def clone(self):
        return copy.deepcopy(self)