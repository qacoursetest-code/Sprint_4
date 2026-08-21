# Sprint_4
1) Написал по одному тесту в файле tests.py на каждую функцию изначального класса main:
- def test_add_new_book_add_two_books
- def test_set_book_genre_one_book
- def test_get_book_genre_one_book
- def test_get_books_with_specific_genre_three_genres
- def test_get_books_genre_five_books_with_genre
- def test_get_books_for_children_three_books
- def test_add_book_in_favorites
- def test_delete_book_from_favorites_one_book
- def test_get_list_of_favorites_books_two_books

2) Использовал фикстуры и параметризацию.
3) Для обособления тестов в рамках фикстур стартовые данные создавались напрямую в конструкторе, а не через методы.
4) В рамках тестовых методов старался где возможно не использовать другие методы, опять же, чтобы были обособленными.
5) Все тесты запускаются через pytest -v tests.py и успешно проходят
