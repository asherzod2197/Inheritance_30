# 30. Kitob o‘qish

class Book:
    def __init__(self, title, pages):
        self.title = title          # kitob nomi
        self.pages = pages          # sahifalar soni

    def total_pages(self):
        """Kitobdagi sahifalar soni"""
        return self.pages

    def __str__(self):
        return f"{self.title:18} | {self.pages:5} sahifa"


# -----------------------------------------------
# Voris sinflar (chiroyli chiqish + emoji)
# -----------------------------------------------

class FictionBook(Book):
    def __str__(self):
        return f"📖 {self.title:16} → {self.pages:4} sahifa (badiiy)"


class NonFictionBook(Book):
    def __str__(self):
        return f"📚 {self.title:16} → {self.pages:4} sahifa (ilmiy)"


# --------------------------------------------------
# O‘qilgan kitoblar ro‘yxatini chiqarish
# --------------------------------------------------

def show_reading_progress(books):
    print("\n" + "═" * 65)
    print("       O‘QILGAN KITOBLAR — SAHIFALAR HISOBI       ".center(65))
    print("═" * 65)
    print("Kitob nomi                    Sahifalar")
    print("─" * 65)

    total_pages_read = 0

    for book in books:
        print(book)
        total_pages_read += book.total_pages()

    print("─" * 65)
    print(f"JAMI O‘QILGAN SAHIFALAR:                  {total_pages_read:6} sahifa")
    print("═" * 65 + "\n")


# Test ma'lumotlari
kitoblar = [
    FictionBook("Alkimyogar", 208),
    NonFictionBook("Python Crash Course", 544),
    FictionBook("1984", 328),
    NonFictionBook("Clean Code", 464),
    FictionBook("Shaytanat", 680),
    NonFictionBook("Deep Learning", 800),
]

show_reading_progress(kitoblar)


# Sizning misol qiymatlaringiz bilan:
print("\nSizning misol kitoblaringiz:\n")
misol_kitoblar = [
    NonFictionBook("Python", 300),
    NonFictionBook("AI", 200),
]

show_reading_progress(misol_kitoblar)
