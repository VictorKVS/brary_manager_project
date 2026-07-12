def format_book_data(data: dict) -> str:
    title = data.get('title', 'Неизвестно')
    author = data.get('author', 'Неизвестно')
    genre = data.get('genre', 'Неизвестно')
    return f"Title: {title}, Author: {author}, Genre: {genre}"
