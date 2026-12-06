"""Kitoblar bilan ishlash (LIB-6: kitob qo‘shish)."""


class BookError(Exception):
    """Kitob ma’lumotlari noto‘g‘ri bo‘lganda ko‘tariladi."""


def add_book(catalog, title, author, isbn, copies):
    """Katalogga yangi kitob qo‘shadi va uni qaytaradi."""
    if not title or not author or not isbn:
        raise BookError("Nomi, muallifi va ISBN majburiy")
    if copies < 1:
        raise BookError("Nusxalar soni 1 dan kam bo‘lmasligi kerak")
    if any(b["isbn"] == isbn for b in catalog):
        raise BookError("Bunday ISBN allaqachon mavjud")
    book = {
        "id": len(catalog) + 1,
        "title": title,
        "author": author,
        "isbn": isbn,
        "copies": copies,
    }
    catalog.append(book)
    return book
