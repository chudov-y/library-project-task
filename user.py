from my_logs import log

MAX_BOOKS_PER_USER = 3

user_books = {}


def borrow_book(username, book):
    """Добавить книгу пользователю с учетом лимита."""
    log.debug(f"Обработка выдачи книги для пользователя '{username}'")
    if book is None:
        log.debug("Книга не найдена (book is None)")
        return "Книга недоступна."

    if username not in user_books:
        log.debug(f"Создаю новую запись для пользователя '{username}'")
        user_books[username] = []

    if len(user_books[username]) >= MAX_BOOKS_PER_USER:
        log.warning(f"Пользователь '{username}' пытается взять книгу, но достиг лимита ({MAX_BOOKS_PER_USER})")
        return f'{username} уже взял максимум книг ({MAX_BOOKS_PER_USER}).'

    user_books[username].append(book)
    log.info(f"Книга успешно выдана пользователю: '{username}', книга: '{book['title']}'")
    log.debug(f"Теперь у пользователя '{username}' {len(user_books[username])} книг")
    return f'{username} взял книгу "{book["title"]}".'


def return_book(username, title):
    """Вернуть книгу в библиотеку."""
    log.debug(f"Обработка возврата книги '{title}' от пользователя '{username}'")
    if username not in user_books:
        log.warning(f"Пользователь '{username}' пытается вернуть книгу '{title}', которой у него нет (пользователь не найден в записях)")
        return f'{username} не брал книги.'

    log.debug(f"У пользователя '{username}' книг на руках: {len(user_books[username])}")

    for book in user_books[username]:
        if book["title"] == title:
            user_books[username].remove(book)
            return f'{username} вернул книгу "{title}".'
    log.warning(f"Пользователь '{username}' пытается вернуть книгу '{title}', которой у него нет")
    return f'{username} не имеет книги "{title}".'


def books_on_hand(username):
    """Информация о книгах у пользователя."""
    log.debug(f"Запрос информации о книгах у пользователя '{username}'")
    books = user_books.get(username, [])
    if not books:
        return f'У {username} нет книг на руках.'

    log.debug(f"У пользователя '{username}' на руках {len(books)} книг")
    result = f'У {username} на руках {len(books)} книг(и):\n'
    for book in books:
        result += f'- {book["title"]}, взята {book["borrowed_at"]}\n'

    return result
