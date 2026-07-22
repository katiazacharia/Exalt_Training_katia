from ChronoIterator import ChronoIterator
from PopularIterator import PopularIterator
class Feed:

    def __init__(self):
        self._items=["post1","ad1","suggested1","post2"]

    
    def create_iterator(self):
        return ChronoIterator(self._items)
    
    def create_popular_iterator(self):
        return PopularIterator(self._items)
    
f1= Feed()    
#iterator = f1.create_iterator()
iterator = f1.create_popular_iterator()

while(iterator.has_next()):
    print(iterator.next())  