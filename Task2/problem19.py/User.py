class User:

    def __init__(self,id, name):
        self.id = id
        self.name = name
        self.email_enabled = True
        self.sms_enabled = True
        self.push_enabled = False