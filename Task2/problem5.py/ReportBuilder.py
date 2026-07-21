from Report import Report
class ReportBuilder:
    def __init__(self):
        self._title="" 
        self._has_toc=False
        self._has_data=False
        self._has_chart=False
        self._has_appendix=False

    def title(self,title):
        self._title= title
        return self
    
    def has_toc(self,has_toc):
        self._has_toc=has_toc
        return self
    
    def has_data(self, value):
        self._has_data = value
        return self

    def has_chart(self, value):
        self._has_chart = value
        return self

    def has_appendix(self, value):
        self._has_appendix = value
        return self
    
    def build(self):
        return Report(self._title,self._has_toc,self._has_data,self._has_chart,self._has_appendix)   