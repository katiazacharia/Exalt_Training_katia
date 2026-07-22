#this is a chain of responsibility design patern ,becaus eeach filter is seperated and if one handler fails it doesn't continue to the next one ,
#the handler must succeed to continue checking the next one 
#
from RateLimitHandler import RateLimitHandler
from AuthHandler import AuthHandler
from VirusHandler import VirusHandler
def main():
    auth = AuthHandler()
    rate = RateLimitHandler()
    virus = VirusHandler()

    auth.set_next(rate)
    rate.set_next(virus)

    request={
        "auth": True,
        "rate": 50,
        "content":"virus" 
       }
    
    result = auth.handle(request)
    print(result)

main()