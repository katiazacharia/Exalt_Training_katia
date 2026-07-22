from Notification import Notification
from EmailNotification import EmailNotification
from SMSNotification import SMSNotification
from PushNotification import PushNotification
class NotificationService:
    def __init__(self):
        self.email = EmailNotification()
        self.sms = SMSNotification()
        self.push = PushNotification()
    
    def notify(self,order):
        message = f"Your order {order.order_id} is now {order.status}"
        if order.user.email_enabled:
            self.email.notify(order.user, message)
        if order.user.sms_enabled:
            self.sms.notify(order.user , message)
        if order.user.push_enabled:
            self.push.notify(order.user , message)