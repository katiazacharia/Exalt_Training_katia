from enum import Enum

class OrderStatus(Enum):
    CREATED = "Created"
    PROCESSED ="Processed"
    SHIPPED = "Shipped"
    CANCELLED = "Cancelled"
    