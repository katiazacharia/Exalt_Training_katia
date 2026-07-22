from Handler import Handler
class AuthDecorator(Handler):
    def __init__(self, handler: Handler):
        self.handler = handler
    def handle(self):
        print("handling auth REquest")
        self.handler.handle()