class EmailObserver:

    def update(self,user,filename):
        print(f"Email sent to {user} confirming upload {filename}")