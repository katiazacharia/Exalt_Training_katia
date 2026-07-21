from Handler import Handler
class RateLimitDecorator(Handler):
    def __init__(self, handler: Handler):
        self.handler = handler
    def handle(self):
        print("handling rate limit REquest")
        self.handler.handle()