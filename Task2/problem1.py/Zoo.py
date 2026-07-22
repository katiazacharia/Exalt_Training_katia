class Zoo:

    def __init__(self, animal):
        self.animal = animal

    def handle_animal(self):
        self.animal.say()
        self.animal.act()
         