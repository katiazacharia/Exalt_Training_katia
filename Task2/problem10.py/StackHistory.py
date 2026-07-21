from Document import Document
from TextCommand import TextCommand
class StackHistory:
    def __init__(self):
       self.history=[]

    def execute(self,command):
        command.execute()
        self.history.append(command)

    def undo(self):
        command = self.history.pop()
        command.undo

if __name__ == "__main__":

    document = Document()
    stack = StackHistory()

    cmd1 = TextCommand(document, "Hello")
    cmd2 = TextCommand(document, "intern")
    cmd3 = TextCommand(document, "katia")

    stack.execute(cmd1)
    document.show()

    stack.execute(cmd2)
    document.show()
    stack.undo()
    document.show()

    stack.execute(cmd3)

    document.show()
