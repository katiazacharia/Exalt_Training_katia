from Command import Command
class TextCommand(Command):
    def __init__(self,document,text):
        self.document = document
        self.text = text

    def execute(self):
        self.document.add_text(self.text)

    def undo(self):
        self.document.text = self.document.text[:-1]