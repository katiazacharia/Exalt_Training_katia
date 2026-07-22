from OrderDecorator import OrderDecorator

class LoggingDecorator(OrderDecorator):
     
     def process_order(self, order):
        print("Logging: order started")
        self.processor.process_order(order)
        print("Logging : order finished")