from CSVParser import CSVParser
from XMLParser import XMLParser

csv = CSVParser()
xml = XMLParser()

csv.parse("data.csv")
print()
xml.parse("data.xml")