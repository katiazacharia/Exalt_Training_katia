from OrderProcessor import OrderProcessor
from ValidationDecorator import ValidationDecorator
from LoggingDecorator import LoggingDecorator
class OrderFacade:

    def __init__(self):
        self.order_processor = OrderProcessor()
        processor = LoggingDecorator(self.order_processor)
        processor = ValidationDecorator(processor)

        self.processor = processor

    def place_order(self, order):
        self.processor.process_order(order)

    def undo_order(self):
        self.order_processor.undo_status()
    
    def redo_order(self):
        self.order_processor.redo_status()