def validate_book_data(data: dict) -> bool:
    if not isinstance(data, dict):
        return False
    required_fields = ['title', 'author', 'genre']
    for field in required_fields:
        if field not in data:
            return False
        if not isinstance(data[field], str):
            return False
        if not data[field].strip():
            return False
    return True
