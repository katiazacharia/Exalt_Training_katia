from API import API
from DB import DB
from Cache import Cache
class FetchFacade:
    def __init__(self):
        self.api = API()
        self.db=DB()
        self.cache=Cache()

    def fetching_data(self,key,table):
        if self.cache.get(key):
            if self.db.fetch(table):
                self.api.call()
                print("api called")
            else:
                print("db couldn't fetch this table")
        else:
            print("couldn't cache this")

if __name__ =="__main__":
    facade=FetchFacade()
    facade.fetching_data(key='user', table ="users")