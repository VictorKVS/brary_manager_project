# 📚 Пакет Python для управления библиотекой

## 📋 Описание проекта

Домашнее задание по теме **"Модули, пакеты, иниты"**. Реализован комплексный пакет Python для управления библиотекой с использованием модулей, вложенных пакетов и файла `__init__.py` для управления импортом.

---

## 🎯 Цель задания

Освоить ключевые концепции модульной архитектуры Python:

- ✅ Создание модулей и пакетов в Python
- ✅ Работу с вложенными пакетами
- ✅ Настройку `__init__.py` для управления импортом
- ✅ Использование `__all__` для контроля экспорта
- ✅ Принципы модульной архитектуры

---

## 🏗️ Структура проекта
```
library_manager_project/
├── library_manager/              ← основной пакет
│   ├── __init__.py               ← настройка импорта
│   ├── catalog.py                ← класс Library
│   ├── report.py                 ← генерация отчётов
│   └── utils/                    ← вложенный пакет
│       ├── __init__.py
│       ├── data_validation.py    ← валидация данных
│       └── formatting.py         ← форматирование
├── main.py                       ← демонстрация работы
├── screenshot.png                ← скриншот работы
└── README.md                     ← описание проекта
```

---

## 📦 Реализованные модули

### 1. `catalog.py` — класс `Library`

Управляет книгами в библиотеке.

|         Метод                      |         Описание           |
|------------------------------------|----------------------------|
| `add_book(title, author, genre)`   | Добавление книги           |
| `remove_book(title)`               | Удаление книги по названию |
| `search_by_title(title)`           | Поиск по названию          |
| `search_by_author(author)`         | Поиск по автору            |
| `search_by_genre(genre)`           | Поиск по жанру             |
| `get_all_books()`                  | Список всех книг           |

### 2. `report.py` — генерация отчётов

- `generate_report(library)` — формирует отчёт о всех книгах в библиотеке

### 3. `utils/data_validation.py` — валидация данных

- `validate_book_data(data)` — проверка корректности данных книги

### 4. `utils/formatting.py` — форматирование

- `format_book_data(data)` — форматирование данных для отчёта в виде:  
  `Title: {title}, Author: {author}, Genre: {genre}`

---

## 🔑 Настройка `__init__.py`

### Корневой пакет `library_manager`:

```python
from .catalog import Library
from .report import generate_report

__all__ = ['Library', 'generate_report']
__version__ = '1.0.0'
```

### Подпакет `utils`:

```python
from .data_validation import validate_book_data
from .formatting import format_book_data

__all__ = ['validate_book_data', 'format_book_data']
```

---

## 🚀 Как использовать

```python
from library_manager import Library, generate_report

# Создаём библиотеку
library = Library()

# Добавляем книги
library.add_book("Война и мир", "Лев Толстой", "Роман")
library.add_book("1984", "Джордж Оруэлл", "Антиутопия")

# Ищем книги по автору
results = library.search_by_author("Толстой")

# Генерируем отчёт
print(generate_report(library))
```

### Запуск демонстрации

```bash
python main.py
```

---

## 📸 Скриншот работы

![Скриншот работы программы](2026-07-12_21-39-11.png)

---

## 🎓 Что я освоил

✅ Создание пакетов и модулей в Python  
✅ Вложенные пакеты (`utils/`)  
✅ Настройка `__init__.py` для управления импортом  
✅ Использование `__all__` для контроля экспорта  
✅ Относительные импорты (`from .module import ...`)  
✅ Принципы модульной архитектуры  
✅ Разделение ответственности между модулями  
✅ Валидация данных и форматирование  

---

## 👤 Автор

**Виктор Куличенко**  
📚 Курс: Python-III, Тема #11  
📅 Дата выполнения: Июль 2026

---

## 📝 Лицензия

Учебный проект, создан в рамках курса по Python.
