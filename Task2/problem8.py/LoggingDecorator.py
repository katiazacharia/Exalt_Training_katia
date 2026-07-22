from Handler import Handler
class LoggingDecorator(Handler):
    
    def __init__(self, handler: Handler):
        self.handler = handler
    def handle(self):
        print("handling Logging REquest") 
        self.handler.handle()