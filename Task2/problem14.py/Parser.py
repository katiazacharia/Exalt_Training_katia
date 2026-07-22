#the design pattern in Template ,because instead of repeating same flow for every parser, 
#we create a template for all parsers, and each one just implement the different part from the others
from abc import ABC, abstractmethod
class Parser(ABC):

    def parse(self,file):
        self.load(file)
        self.validate(file)
        self.transform(file)
        self.export(file)


    def load(self,file):
        print("load ")

    @abstractmethod
    def validate(self,file):
        pass

    @abstractmethod
    def transform(self,file):
        pass

    def export(self,file):
        print("export")