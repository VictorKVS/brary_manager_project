from .utils.data_validation import validate_book_data

class Library:
    def __init__(self):
        self._books = []
    
    def add_book(self, title: str, author: str, genre: str) -> bool:
        book_data = {'title': title, 'author': author, 'genre': genre}
        if not validate_book_data(book_data):
            print(f"   ❌ Невозможно добавить книгу: некорректные данные")
            return False
        self._books.append(book_data)
        print(f"   ✅ Книга '{title}' добавлена в библиотеку")
        return True
    
    def remove_book(self, title: str) -> bool:
        for i, book in enumerate(self._books):
            if book['title'].lower() == title.lower():
                removed = self._books.pop(i)
                print(f"   ✅ Книга '{removed['title']}' удалена из библиотеки")
                return True
        print(f"   ❌ Книга '{title}' не найдена в библиотеке")
        return False
    
    def search_by_title(self, title: str) -> list:
        return [book for book in self._books if title.lower() in book['title'].lower()]
    
    def search_by_author(self, author: str) -> list:
        return [book for book in self._books if author.lower() in book['author'].lower()]
    
    def search_by_genre(self, genre: str) -> list:
        return [book for book in self._books if genre.lower() in book['genre'].lower()]
    
    def get_all_books(self) -> list:
        return self._books.copy()
    
    def __len__(self):
        return len(self._books)
    
    def __str__(self):
        return f"Библиотека: {len(self._books)} книг"
