def read_books(filename):
    books = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(",")
            if len(parts) != 3:
                print(f"Пропущено некоректний рядок: {line}")
                continue
            books.append(parts)
    return books


try:
    books = read_books("books.txt")
except FileNotFoundError:
    print("Файл books.txt не знайдено.")
    exit()
except IOError as e:
    print(f"Помилка читання файлу books.txt: {e}")
    exit()

print("Список книг:")
for author, title, year in books:
    print(f"{title} ({author}, {year})")

year = input("\nВведіть рік: ").strip()
try:
    with open("books_by_year.txt", "w", encoding="utf-8") as f:
        count = 0
        for author, title, book_year in books:
            if book_year == year:
                f.write(f"{author},{title},{book_year}\n")
                count += 1
    print(f"Книг за {year} роком записано у books_by_year.txt: {count}")
except IOError as e:
    print(f"Помилка запису у файл books_by_year.txt: {e}")

filename = input("\nВведіть ім'я файлу: ").strip()
try:
    all_books = read_books(filename)
    remaining = [b for b in all_books if b[0] != "Шевченко"]

    with open(filename, "w", encoding="utf-8") as f:
        for author, title, book_year in remaining:
            f.write(f"{author},{title},{book_year}\n")

    print(f"\nКниги після видалення автора Шевченко (файл {filename}):")
    for author, title, book_year in remaining:
        print(f"{title} ({author}, {book_year})")
except FileNotFoundError:
    print(f"Помилка: файл '{filename}' не знайдено.")
except IOError as e:
    print(f"Помилка роботи з файлом '{filename}': {e}")
