import uuid

class Task:
    def __init__(self,title,priority):
        self.id=str(uuid.uuid4())
        self.title = title
        self.priority = priority
        self.done = False
    
    def mark_done(self):
        self.done=True

    def change_priority(self, new_priority):
        self.priority = new_priority

    