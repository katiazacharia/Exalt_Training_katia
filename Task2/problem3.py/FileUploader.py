class FileUploader:
    def __init__(self):
        self.subscribers=[]

    def attach(self,subscriber):
        if subscriber not in self.subscribers:
            self.subscribers.append(subscriber)

    def deattach(self,subscriber):
        try:
            self.subscribers.remove(subscriber)
        except: ValueError
        pass
         
    def notify(self,user,filename):
        for subscriber in self.subscribers:
            subscriber.update(user,filename)

    def upload_file(self,user,filename):
        print(f"{user} uploaded {filename}")
        self.notify(user,filename)