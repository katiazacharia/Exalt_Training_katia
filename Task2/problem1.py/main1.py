from Cat import Cat
from Dog import Dog
from Bird import Bird
from Fish import Fish
from Zoo import Zoo
class Main():


    def run(self):
        
        animals = {'cat' : Cat(),
                    'bird' : Bird(),
                    'fish' : Fish(),
                    'dog' : Dog()
                     }
        while True:
            animal_type = input("Enter the animal type (cat, bird, fish, dog) or 'q' to quit: ").lower().strip()

            if animal_type == "q":
                break

            if animal_type in animals:
                zoo = Zoo(animals[animal_type])
                zoo.handle_animal()

            else:
                print("Invalid animal type,please try again")


program = Main()
program.run()
