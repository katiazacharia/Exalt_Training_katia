from Handler import Handler
class AuthHandler(Handler):

    def handle(self,request):
        if not request.get("auth"):
            print("auth failed")
            return False
        
        if self.next:
            return self.next.handle(request)
        
        return True