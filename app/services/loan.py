from datetime import date, timedelta

LOAN_DAYS = 14
FINE_PER_DAY = 500  # so‘m


class LoanError(Exception):
    """Kitob berish mumkin bo‘lmaganda ko‘tariladi."""


def issue_book(book, reader, today=None):
    """Kitobni o‘quvchiga beradi va qaytarish muddatini hisoblaydi."""
    today = today or date.today()
    if book["copies"] <= 0:
        raise LoanError("Kitob nusxalari qolmagan")
    if reader.get("unpaid_fine", 0) > 0:
        raise LoanError("O‘quvchida to‘lanmagan jarima bor")
    book["copies"] -= 1
    return {
        "book_id": book["id"],
        "reader_id": reader["id"],
        "issued": today,
        "due": today + timedelta(days=LOAN_DAYS),
    }


def calculate_fine(due, returned):
    """Muddati o‘tgan har bir kun uchun jarimani hisoblaydi."""
    if returned <= due:
        return 0
    return (returned - due).days * FINE_PER_DAY
