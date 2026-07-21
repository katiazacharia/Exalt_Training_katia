class History:

    def __init__(self):
        self.historry =[]

    def save(self, memento):
        self.historry.append(memento)

    def undo(self):
        return self.historry.pop()