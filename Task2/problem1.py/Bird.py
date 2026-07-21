from Animal import Animal
class Bird(Animal):
    def __init__(self):
        super().__init__()
    
    def say(self):
        print("Bird says Tweet!")
    
    def act(self):
        print("Bird flies in the sky")