from .catalog import Library
from .utils.formatting import format_book_data

def generate_report(library: Library) -> str:
    books = library.get_all_books()
    if not books:
        return "📭 Библиотека пуста. Книг нет."
    
    lines = [
        "=" * 60,
        "📚 ОТЧЁТ О КНИГАХ В БИБЛИОТЕКЕ",
        "=" * 60,
        f"Всего книг: {len(books)}",
        "-" * 60,
    ]
    
    for i, book in enumerate(books, 1):
        formatted = format_book_data(book)
        lines.append(f"{i}. {formatted}")
    
    lines.append("=" * 60)
    return "\n".join(lines)
