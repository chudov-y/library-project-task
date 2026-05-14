import json
from pathlib import Path
from datetime import datetime
from my_logs import log

library_books = []  # Список всех книг


def load_books_from_file():
    """Загрузить книги из JSON файла."""
    log.debug("Начинаю загрузку книг из файла")
    path = Path("data/books.json") # Сюда можно подставить books_invalid.json, books_without_author.json
    if not path.exists():
        log.critical("Файл data/books.json не найден. Библиотека не может стартовать корректно")
        return "Файл с книгами не найден."

    try:
        with open(path, "r", encoding="utf-8") as file:
            books_data = json.load(file)
        log.debug(f"Файл успешно прочитан, найдено {len(books_data)} записей")

        if not isinstance(books_data, list):
            log.error("Неверный формат файла: ожидался список, получен другой тип")
            return "Ошибка: неверный формат файла с книгами."

    except json.JSONDecodeError as e:
        log.error(f"JSONDecodeError при чтении файла: {e}")
        return "Ошибка: не удалось прочитать JSON."

    for book in books_data:
        title = book.get("title")
        author = book.get("author")

        if not title or not author:
            log.warning(f"Пропущена запись: отсутствует title или author (title={title}, author={author})")
            continue
        library_books.append({
            "title": title,
            "author": author,
            "available": True
        })
        log.info(f"Книга успешно добавлена в библиотеку: '{title}', автор: {author}")

    log.debug(f"Загрузка завершена. Всего загружено {len(library_books)} книг")
    return f"Загружено {len(books_data)} книг(и) из файла."


def add_book(title, author):
    """Добавить книгу в библиотеку."""
    log.debug(f"Добавляю книгу: '{title}', автор: {author}")
    book = {"title": title, "author": author, "available": True}
    library_books.append(book)
    log.info(f"Книга успешно добавлена в библиотеку: '{title}', автор: {author}")
    log.debug(f"Всего в библиотеке теперь: {len(library_books)} книг")

    return f'Книга "{title}" добавлена в библиотеку.'


def list_books():
    """Вывести список всех книг."""
    log.debug(f"Запрос списка всех книг. Всего книг в библиотеке: {len(library_books)}")
    if not library_books:
        log.debug("Библиотека пуста")
        return "В библиотеке пока нет книг."

    result = "Список книг:\n"
    for book in library_books:
        status = "Доступна" if book["available"] else "Выдана"
        result += f'- {book["title"]} ({book["author"]}) — {status}\n'
    log.debug("Список книг сформирован")
    return result


def checkout_book(title):
    """Выдать книгу пользователю."""
    log.debug(f"Ищу книгу для выдачи: '{title}'")
    for book in library_books:
        if book["title"].lower() == title.lower() and book["available"]:
            book["available"] = False
            book["borrowed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
            log.debug(f"Книга '{title}' найдена и будет выдана")
            return book
    log.debug(f"Книга '{title}' не найдена или недоступна")
    return None
