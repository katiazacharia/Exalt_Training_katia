class LoggerObserver:

    def update(self,user,filename):
        print(f"[LOG] {user} uploaded {filename}")