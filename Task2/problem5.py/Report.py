#this is a builder design patter problem because there a alot of constructors, each qith a different parameters, 
# and the builder method solves this issue

class Report:
    def __init__(self,title,has_toc,has_data,has_chart,has_appendix):
        self.title=title
        self.has_toc =has_toc
        self.has_data = has_data
        self.has_chart= has_chart
        self.has_appendix=has_appendix

    
    def show(self):
        print("Title:", self.title)
        print("toc:", self.has_toc)
        print("data:", self.has_data)
        print("chart:", self.has_chart)
        print("appendix:", self.has_appendix)