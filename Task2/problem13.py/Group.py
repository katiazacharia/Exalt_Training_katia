from Shape import Shape
from Rectangle import Rectangle
from Circle import Circle
class Group(Shape):

    def __init__(self):
        self.shapes = []

    def add(self,shape):
        self.shapes.append(shape)

    def draw(self):
        for s in self.shapes:
           s.draw() 


def main():
    r = Rectangle()
    c = Circle()

    group = Group()

    group.add(r)
    group.add(c)

    group.draw()

main()