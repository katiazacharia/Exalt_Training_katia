from Handler import Handler
class RateLimitHandler(Handler):

    def handle(self,request):
        if request.get("rate") >100:
            print("rate limit handler failed")
            return False
        
        if self.next:
            return self.next.handle(request)
        
        return True