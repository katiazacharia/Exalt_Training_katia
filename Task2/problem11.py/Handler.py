from abc import ABC, abstractmethod

class Handler:
    
    def __init__(self):
        self.next =None
    
    def set_next(self,handler):
        self.next=handler

    @abstractmethod
    def handle(self,request):
        pass