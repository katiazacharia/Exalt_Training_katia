from Mediator import Mediator
class ChatRoom(Mediator):

    def __init__(self):
        self.users =[]

    def add_user(self,user):
        self.users.append(user)

    def broadcast(self,message,sender):
        for u in self.users:
            if u != sender:
                u.receive(message)