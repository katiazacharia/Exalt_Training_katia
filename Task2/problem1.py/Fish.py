from Animal import Animal
class Fish(Animal):
    def __init__(self):
        super().__init__()
    
    def say(self):
        print("Fish says Blub!")
    
    def act(self):
        print("Fish swims in the tank")