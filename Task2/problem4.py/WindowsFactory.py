from WidgetFactory import WidgetFactory
from WindowsButton import WindowsButton
from WindowsScrollBar import WindowsScrollBar
class WindowsFactory(WidgetFactory):

    def create_button(self):
        return WindowsButton()
    
    def create_scrollbar(self):
        return WindowsScrollBar()