from WindowsFactory import WindowsFactory
from MacFactory import MacFactory
from LinuxFactory import LinuxFactory
def draw_ui(factory):
    button = factory.create_button()
    scrollbar= factory.create_scrollbar()


    button.draw()
    scrollbar.draw()

def main():
    f1=WindowsFactory()
    f2= MacFactory()
    f3=LinuxFactory()
    draw_ui(f1)
    draw_ui(f2)
    draw_ui(f3)


if __name__ == "__main__":
    main()