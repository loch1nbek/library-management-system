"""O‘quvchilar bilan ishlash (LIB-9: ro‘yxatga olish)."""

import re


class ReaderError(Exception):
    """O‘quvchi ma’lumotlari noto‘g‘ri bo‘lganda ko‘tariladi."""


PHONE_RE = re.compile(r"^\+998\d{9}$")


def register_reader(readers, full_name, phone):
    """Yangi o‘quvchini ro‘yxatga oladi va bilet raqamini beradi."""
    if not full_name or not phone:
        raise ReaderError("F.I.Sh. va telefon majburiy")
    if not PHONE_RE.match(phone):
        raise ReaderError("Telefon raqami +998XXXXXXXXX formatida bo‘lsin")
    reader = {
        "id": len(readers) + 1,
        "card": f"LIB-{len(readers) + 1:05d}",
        "full_name": full_name,
        "phone": phone,
        "unpaid_fine": 0,
    }
    readers.append(reader)
    return reader
