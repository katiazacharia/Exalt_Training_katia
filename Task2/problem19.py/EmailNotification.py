from Notification import Notification
class EmailNotification(Notification):

    def notify(self, user, message):
        print(f"[Email] Sent to {user.name}: {message}")