from FlyweightFactory import FlyweightFactory
from Character import Character
from CharacterStyle import CharacterStlye

def main():
    factory = FlyweightFactory()
    chars =[]

    for i,c in enumerate("hello katia"):
        style = factory.get_style("Arial",12)
        chars.append(Character(c,i,style))
    

main()