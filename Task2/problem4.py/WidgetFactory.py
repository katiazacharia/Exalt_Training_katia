from abc import ABC, abstractmethod

class WidgetFactory(ABC):

    @abstractmethod
    def create_button(self):
        pass


    @abstractmethod
    def create_scrollbar(self):
        pass