class Document:
    def __init__(self):
        self.text=""

    def add_text(self,text):
        self.text+= text
    
    def delete_text(self):
        self.text = self.text[:-1]

    def show(self):
        print(self.text)