import pytest
from main import BooksCollector # Это в принципе не используется, все экземпляры создаются через фикстуры, но пускай будет:)

class TestBooksCollector:

    # 1) Добавляем две книги и проверяем что добавилось именно две
    def test_add_new_book_add_two_books(self, collector):
        
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        assert collector.books_genre == {
            'Гордость и предубеждение и зомби': '',
            'Что делать, если ваш кот хочет вас убить': ''
            }


    # 2) Устанавливаем (по факту меняем) книге жанр и проверяем его
    def test_set_book_genre_one_book(self, collector_with_book_and_genre):

        collector_with_book_and_genre.set_book_genre('Гордость и предубеждение и зомби', 'Детективы')

        # Обращение напрямую к словарю чтобы тест был хотя бы частично обособлен от других методов
        assert collector_with_book_and_genre.books_genre['Гордость и предубеждение и зомби'] == 'Детективы'


    # 3) Проверяем жанр у книги
    def test_get_book_genre_one_book(self, collector_with_book_and_genre):

        assert collector_with_book_and_genre.get_book_genre('Гордость и предубеждение и зомби') == 'Фантастика'


    # 4) Проверяем список книг с определенным жанром

    # Сетап проверки на трех жанрах с ожидаемым результатом книг по каждому жанру
    @pytest.mark.parametrize(
    'genre, expected_books',
    [
        (
            'Фантастика',
            [
                'Гордость и предубеждение и зомби',
                'Задача трех тел',
                'Основание'
            ]
        ),
        (
            'Ужасы',
            [
                'Что делать, если ваш кот хочет вас убить'
            ]
        ),
        (
            'Комедии',
            []
        )
    ]
)
    # Проверка выдачи книг по жанрам, сравнение ОР и ФР
    def test_get_books_with_specific_genre_three_genres(
            self,
            collector_with_five_books_with_genre,
            genre,
            expected_books
    ):
        assert collector_with_five_books_with_genre.get_books_with_specific_genre(
            genre
    ) == expected_books


    # 5) Проверяем словарь книг
    def test_get_books_genre_five_books_with_genre(self, collector_with_five_books_with_genre):

        assert collector_with_five_books_with_genre.get_books_genre() == {
    'Гордость и предубеждение и зомби': 'Фантастика',
    'Что делать, если ваш кот хочет вас убить': 'Ужасы',
    'Задача трех тел': 'Фантастика',
    'Основание': 'Фантастика',
    'Шерлок Холмс': 'Детективы'
    }


    # 6) Проверка книг по жанрам для детей
    def test_get_books_for_children_three_books(self, collector_with_five_books_with_genre):
        assert collector_with_five_books_with_genre.get_books_for_children() == [
            'Гордость и предубеждение и зомби',
            'Задача трех тел',
            'Основание',
        ]


    # 7) Проверка добавления книг в избранное

    # Параметризация на добавление двух книг в избранное
    @pytest.mark.parametrize(
    'book',
    [
        'Гордость и предубеждение и зомби',
        'Задача трех тел',
    ]
    )
    # Добавление по очереди книг в избранное
    def test_add_book_in_favorites(self, collector_with_five_books_with_genre, book):
        collector_with_five_books_with_genre.add_book_in_favorites(book)
        assert book in collector_with_five_books_with_genre.favorites


    # 8) Тест удаления книг из избранного
    def test_delete_book_from_favorites_one_book(self, collector_with_favorite_book):
        collector_with_favorite_book.delete_book_from_favorites('Гордость и предубеждение и зомби')

        assert collector_with_favorite_book.favorites == ['Задача трех тел']


    # 9) Проверка получения списка книг из избранного
    def test_get_list_of_favorites_books_two_books(self, collector_with_favorite_book):

        assert collector_with_favorite_book.get_list_of_favorites_books() == [
            'Задача трех тел',
            'Гордость и предубеждение и зомби'
            ]
