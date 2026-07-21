import uuid

class Task:
    def __init__(self,title:str,priority:int):
        self.id=str(uuid.uuid4())
        self.__title = title
        self.__priority = priority
        self.done = False
    
    def mark_done(self):
        self.done=True 

    def change_priority(self, new_priority:int):
        self.__priority = new_priority

    def get_title(self):
        return self.__title
    
    def get_priority(self):
        return self.__priority

    