from DrawingMemento import DrawingMemento
class Drawing:
    def __init__(self):
        self.shapes = []

    def add_shape(self, shape):
        self.shapes.append(shape)

    def save(self):
        return DrawingMemento(self.shapes)
    
    def restore(self,memento):
        self.shapes = memento.shapes.copy()