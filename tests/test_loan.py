from datetime import date

import pytest

from app.services.loan import LoanError, calculate_fine, issue_book


def test_issue_book_decreases_copies_and_sets_due_date():
    book = {"id": 1, "copies": 2}
    reader = {"id": 7, "unpaid_fine": 0}
    loan = issue_book(book, reader, today=date(2026, 11, 2))
    assert book["copies"] == 1
    assert loan["due"] == date(2026, 11, 16)


def test_issue_book_without_copies_raises_error():
    book = {"id": 1, "copies": 0}
    with pytest.raises(LoanError):
        issue_book(book, {"id": 7, "unpaid_fine": 0})


def test_issue_book_with_unpaid_fine_raises_error():
    book = {"id": 1, "copies": 3}
    with pytest.raises(LoanError):
        issue_book(book, {"id": 7, "unpaid_fine": 1500})


def test_fine_is_zero_when_returned_on_time():
    assert calculate_fine(date(2026, 11, 16), date(2026, 11, 16)) == 0


def test_fine_for_four_days_late():
    assert calculate_fine(date(2026, 11, 16), date(2026, 11, 20)) == 2000
