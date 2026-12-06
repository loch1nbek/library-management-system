from datetime import date, timedelta


def issue_book(book, reader):
    book["copies"] -= 1
    return {
        "book_id": book["id"],
        "reader_id": reader["id"],
        "due": date.today() + timedelta(days=14),
    }
