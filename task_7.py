class Book:
    def __init__(self, name, autor, year):
        self.name = name
        self.autor = autor
        self.year = year

    def describe(self):
        return f"{self.name} - {self.autor}, {self.year}"


class Catalog:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def search_book(self, part_name):
        for book in self.books:
            if part_name.lower() in book.name.lower():
                print(book.describe())

    def books_by_author(self, autor):
        for book in self.books:
            if book.autor.lower() == autor.lower():
                print(book.describe())

    def sort_by_year(self):
        sorted_books = sorted(self.books, key=lambda book: book.year)

        for book in sorted_books:
            print(book.describe())


# Создание каталога
catalog = Catalog()

# Создание книг
book1 = Book("Python для начинающих", "Иванов", 2020)
book2 = Book("Основы программирования", "Петров", 2018)
book3 = Book("Python и ООП", "Иванов", 2023)
book4 = Book("Алгоритмы и структуры данных", "Сидоров", 2019)

# Добавление книг в каталог
catalog.add_book(book1)
catalog.add_book(book2)
catalog.add_book(book3)
catalog.add_book(book4)

# Поиск по части названия
print("Поиск книги:")
catalog.search_book("python")

# Книги выбранного автора
print("\\nКниги Иванова:")
catalog.books_by_author("Иванов")

# Весь каталог по годам
print("\\nКаталог по годам:")
catalog.sort_by_year()

# КОНКРЕТНО ЭТОТ КОД ПИСАЛ НЕ Я, А CHAT_GPT, ПОТОМУ-ЧТО Я ЗАБЫЛ СОХРАНИТЬ МОЮ ВЕРСИЮ КОДА Т-Т