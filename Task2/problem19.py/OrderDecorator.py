from OrderHandler import OrderHandler
class OrderDecorator(OrderHandler):

    def __init__(self, processor):
        self.processor = processor

    def process_order(self, order):
        self.processor.process_order(order)