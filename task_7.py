class Book:
    __init__(self, name, autor, year):
        self.name = name
        self.autor = autor
        self.year = year

    def describe(self):
        return f"{self.name} - {self.autor}, {self.year}"
