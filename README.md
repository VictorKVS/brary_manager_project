# 📚 Пакет Python для управления библиотекой

## 📋 Описание проекта

Домашнее задание по теме **"Модули, пакеты, иниты"**. Реализован комплексный пакет Python для управления библиотекой с использованием модулей, вложенных пакетов и файла `__init__.py` для управления импортом.

## 🎯 Цель задания

Освоить:
- Создание модулей и пакетов в Python
- Работу с вложенными пакетами
- Настройку `__init__.py` для управления импортом
- Использование `__all__` для контроля экспорта
- Принципы модульной архитектуры

## 🏗️ Структура проекта
##library_manager_project/
##│ ├── init.py
##│ ├── catalog.py
##│ ├── report.py
##│ └── utils/
##│ ├── init.py
##│ ├── data_validation.py
##│ └── formatting.py
##├── main.py
##├── screenshot.png
## └── README.md


## 📦 Реализованные модули

### 1. catalog.py — класс Library
- `add_book(title, author, genre)` — добавление книги
- `remove_book(title)` — удаление по названию
- `search_by_title/author/genre()` — поиск
- `get_all_books()` — список всех книг

### 2. report.py — генерация отчётов
- `generate_report(library)` — отчёт о всех книгах

### 3. utils/data_validation.py
- `validate_book_data(data)` — проверка корректности

### 4. utils/formatting.py
- `format_book_data(data)` — форматирование для отчёта

## 🔑 Настройка __init__.py

Корневой пакет `library_manager`:
```python
from .catalog import Library
from .report import generate_report
__all__ = ['Library', 'generate_report']

Подпакет utils:
from .data_validation import validate_book_data
from .formatting import format_book_data
__all__ = ['validate_book_data', 'format_book_data']

📸 Скриншот работы
🎓 Что я освоил
✅ Создание пакетов и модулей
✅ Вложенные пакеты (utils/)
✅ Настройка init.py
✅ Использование all
✅ Относительные импорты
✅ Модульная архитектура
👤 Автор
Виктор Куличенко
Курс: Python-III, Тема #11
Дата: Июль 2026

