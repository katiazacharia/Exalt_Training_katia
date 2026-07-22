from OrderDecorator import OrderDecorator 
from LogLevel import LogLevel

class ValidationDecorator (OrderDecorator):
     
     def process_order(self, order):
        print("validation: order started")
        if order.user is not None and order.order_id is not None:
            self.processor.process_order(order)
            print("validating : order finished")
        else:
            print("Invalid order")
 