from CharacterStyle import CharacterStlye
class FlyweightFactory:

    def __init__(self):
        self.styles = {}

    def get_style(self, font, size):

        key = (font, size)

        if key not in self.styles:
            self.styles[key] = CharacterStlye(font,size)
        else:
            self.styles[key]
