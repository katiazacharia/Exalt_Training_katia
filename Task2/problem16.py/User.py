class User:

    def __init__(self,name,mediator):
        self.name = name
        self.mediator = mediator

    def send(self,message):
        print(self.name," sent a message that says: ",message)
        self.mediator.broadcast(message,self)


    def receive(self,message):
        print(self.name," received :", message)