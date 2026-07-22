from Handler import Handler
class VirusHandler(Handler):

    def handle(self,request):
        if "virus" in request.get("content"):
            print("virus handler failed")
            return False
        
        if self.next:
            return self.next.handle(request)
        
        return True