import pytest
from main import BooksCollector


# Фикстура для создания экземпляра объекта
@pytest.fixture
def collector():
    return BooksCollector()


# Фикстура с добавлением одной книги с жанром напрямую,
# чтобы не использовать другие методы BooksCollector в фикстурах и они были независимыми
@pytest.fixture
def collector_with_book_and_genre():
    collector = BooksCollector()

    collector.books_genre = {
        'Гордость и предубеждение и зомби': 'Фантастика',
    }
    return collector


# Фикстура для добавления нескольких книг с жанрами сразу в словарь
@pytest.fixture
def collector_with_five_books_with_genre():
    collector = BooksCollector()

    collector.books_genre = {
    'Гордость и предубеждение и зомби': 'Фантастика',
    'Что делать, если ваш кот хочет вас убить': 'Ужасы',
    'Задача трех тел': 'Фантастика',
    'Основание': 'Фантастика',
    'Шерлок Холмс': 'Детективы'
    }
    return collector

# Фикстура для добавления книг в общий список и в избранное напрямую
@pytest.fixture
def collector_with_favorite_book():
    collector = BooksCollector()

    collector.books_genre = {
        'Задача трех тел': 'Фантастика',
        'Гордость и предубеждение и зомби': 'Фантастика'
        }
    collector.favorites = [
        'Задача трех тел',
        'Гордость и предубеждение и зомби'
    ]
    return collector
