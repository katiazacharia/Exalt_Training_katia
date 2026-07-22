from Parser import Parser

class CSVParser(Parser):

    def validate(self, file):
        print("CSV validating")

    def transform(self, file):
        print("CSV transforming")
    