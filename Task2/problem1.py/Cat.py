from Animal import Animal
class Cat(Animal):
    def __init__(self):
        super().__init__()
    
    def say(self):
        print("Cat says Meow!")

    def act(self):
        print("Cat climbs the tree")
