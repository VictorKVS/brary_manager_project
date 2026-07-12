from library_manager import Library, generate_report
from library_manager.utils import validate_book_data, format_book_data

def main():
    print("=" * 60)
    print("📚 СИСТЕМА УПРАВЛЕНИЯ БИБЛИОТЕКОЙ — ДЕМО")
    print("=" * 60)
    
    library = Library()
    
    print("\n📖 ДОБАВЛЕНИЕ КНИГ")
    print("-" * 60)
    library.add_book("Война и мир", "Лев Толстой", "Роман")
    library.add_book("Анна Каренина", "Лев Толстой", "Роман")
    library.add_book("Преступление и наказание", "Фёдор Достоевский", "Роман")
    library.add_book("Мастер и Маргарита", "Михаил Булгаков", "Фантастика")
    library.add_book("1984", "Джордж Оруэлл", "Антиутопия")
    
    print("\n⚠️  ВАЛИДАЦИЯ ДАННЫХ")
    print("-" * 60)
    print("\n1. Попытка добавить книгу с пустым названием:")
    library.add_book("", "Автор", "Жанр")
    
    print("\n2. Прямая проверка валидации:")
    bad_data = {'title': '', 'author': 'Автор', 'genre': 'Жанр'}
    print(f"   Данные корректны? {validate_book_data(bad_data)}")
    
    good_data = {'title': 'Книга', 'author': 'Автор', 'genre': 'Жанр'}
    print(f"   Данные корректны? {validate_book_data(good_data)}")
    
    print("\n\n🔍 ПОИСК КНИГ")
    print("-" * 60)
    print("\n1. Поиск по автору 'Толстой':")
    results = library.search_by_author("Толстой")
    for book in results:
        print(f"   • {format_book_data(book)}")
    
    print("\n2. Поиск по жанру 'Роман':")
    results = library.search_by_genre("Роман")
    for book in results:
        print(f"   • {format_book_data(book)}")
    
    print("\n\n🗑️  УДАЛЕНИЕ КНИГ")
    print("-" * 60)
    library.remove_book("1984")
    library.remove_book("Несуществующая книга")
    
    print("\n\n📊 ОТЧЁТ")
    print("-" * 60)
    print("\n" + generate_report(library))
    
    print("\n\n📋 ИНФОРМАЦИЯ О БИБЛИОТЕКЕ")
    print("-" * 60)
    print(f"   {library}")
    print(f"   Количество книг: {len(library)}")
    
    from datetime import datetime
    print("\n" + "=" * 60)
    print(f"📅 Скрипт выполнен: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}")
    print("=" * 60)

if __name__ == "__main__":
    main()
