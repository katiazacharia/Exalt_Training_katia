from Command import Command
class ChangeStatusCommand(Command):

    def __init__(self, order, old_status, new_status):
        self.order = order
        self.old_status = old_status
        self.new_status = new_status

    def execute(self):
        self.order.status = self.new_status
        
        
    def undo(self):
        self.order.status = self.old_status
            

