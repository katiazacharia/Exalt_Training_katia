from Drawing import Drawing
from History import History

def main():
    drawing = Drawing()
    history = History()

    drawing.add_shape("circle")
    history.save(drawing.save())

    drawing.add_shape("rectangle")
    history.save(drawing.save())

    drawing.add_shape("triangle")

    drawing.restore(history.undo())

    print(drawing.shapes)

main()