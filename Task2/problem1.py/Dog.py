from Animal import Animal
class Dog(Animal):
    def __init__(self):
        super().__init__()

    def say(self):
        print("Dog says Woof!")
    
    def act(self):
        print("Dog runs in the yard")

