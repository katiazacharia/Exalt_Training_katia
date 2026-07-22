from LinuxScrollBar import LinuxScrollBar
from LinuxButton import LinuxButton
from WidgetFactory import WidgetFactory
class LinuxFactory(WidgetFactory):

    def create_button(self):
        return LinuxButton()


    def create_scrollbar(self):
        return LinuxScrollBar()