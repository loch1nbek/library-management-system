import pytest

from app.services.books import BookError, add_book


def test_add_book_saves_book_to_catalog():
    catalog = []
    book = add_book(catalog, "Alisher Navoiy", "Xamsa", "978-1", 3)
    assert catalog == [book]
    assert book["copies"] == 3


def test_add_book_rejects_duplicate_isbn():
    catalog = []
    add_book(catalog, "Kitob", "Muallif", "978-1", 1)
    with pytest.raises(BookError):
        add_book(catalog, "Boshqa", "Muallif", "978-1", 1)


def test_add_book_requires_positive_copies():
    with pytest.raises(BookError):
        add_book([], "Kitob", "Muallif", "978-2", 0)
