class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def get_info(self):
        return f"Название книги: {self.title}, Автор: {self.author}, Год издания: {self.year}"
    
book_title = input("Введите название книги:")
book_author = input('Введите автора книги:')
book_year = input('Введите год издания:')

book1 = Book(book_title, book_author,book_year)
print(book1.get_info())
