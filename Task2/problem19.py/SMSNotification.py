from Notification import Notification
class SMSNotification(Notification):

    def notify(self, user, message):
        print(f"[SMS] Sent to {user.name}: {message}")