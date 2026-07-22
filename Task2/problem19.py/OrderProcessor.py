from OrderStatus import OrderStatus
from LogLevel import LogLevel
from NotificationService import NotificationService
from ChangeStatusCommand import ChangeStatusCommand
from Logger import Logger
from OrderHandler import OrderHandler
from CommandQueue import CommandQueue
class OrderProcessor(OrderHandler): 

    def __init__(self):
        self.history = []
        self.redo_stack = []
        self.notification_service = NotificationService()
        self.logger = Logger()
        self.command_queue = CommandQueue()


    def process_order(self,order):
        print(f"Processing order {order.order_id} for user {order.user.name}")
        command = ChangeStatusCommand(order,order.status , OrderStatus.PROCESSED)
        #command.execute()
        self.command_queue.add(command)
        self.command_queue.process_next()

        self.history.append(command)
        self.redo_stack.clear()
        self.notification_service.notify(order)
        #self.logger.log(LogLevel.INFO,"Order processed successfully")
        print("Order processed successfully")

    def undo_status(self):
        if self.history:
            lcommand= self.history.pop()
            lcommand.undo()
            self.redo_stack.append(lcommand)
            self.logger.log(LogLevel.INFO,"Order status undone")
        else:
            self.logger.log(LogLevel.ERROR, "Nothing to undo")

    def redo_status(self):
        if self.redo_stack:
            rcommand = self.redo_stack.pop()
            rcommand.execute()
            self.history.append(rcommand)
            self.logger.log(LogLevel.INFO,"Order status redone")
        else:
            self.logger.log(LogLevel.ERROR, "Nothing to redo")

      
  