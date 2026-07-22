from Notification import Notification
class PushNotification(Notification):

    def notify(self, user, message):
        print(f"[Push] Sent to {user.name}: {message}")