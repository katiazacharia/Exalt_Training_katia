from MacButton import MacButton
from MacScrollBar import MacScrollBar
from WidgetFactory import WidgetFactory
class MacFactory(WidgetFactory):

    def create_button(self):
        return MacButton()


    def create_scrollbar(self):
        return MacScrollBar()