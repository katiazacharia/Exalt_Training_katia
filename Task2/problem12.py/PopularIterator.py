from Iterator import Iterator
class PopularIterator(Iterator):

    def __init__(self,items):
        self.items= sorted(items)
        self.index=0

    def has_next(self):
        return self.index < len(self.items)
    
    def next(self):
       item =  self.items[self.index]
       self.index +=1
       return item