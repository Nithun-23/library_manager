from models import Book, DVD, LibraryItem, Magazine, Member


def main():
    book = Book("Python 101", 1, "A. Rao")
    magazine = Magazine("Science Monthly", 2, 42)
    dvd = DVD("Planet Earth", 3, 90)
    alice = Member("Alice", 101)
    bob = Member("Bob", 102, max_items=1)

    try:
        alice.borrow(book)
        print("Alice borrowed:", book.describe())
    except ValueError as e:
        print("Could not borrow:", e)

    try:
        bob.borrow(book)
    except ValueError as e:
        print("Could not borrow:", e)

    try:
        bob.borrow(magazine)
        print("Bob borrowed:", magazine.describe())
        bob.borrow(dvd)
    except ValueError as e:
        print("Could not borrow:", e)

    print("Alice's borrowed titles:", alice.borrowed_titles())
    print("Bob's borrowed titles:", bob.borrowed_titles())

    try:
        bob.return_item(book)
    except ValueError as e:
        print("Could not return:", e)

    try:
        alice.return_item(book, days_late=-1)
    except ValueError as e:
        print("Could not return:", e)

    items = [book, magazine, dvd]
    for item in items:
        print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

    try:
        print("Alice returned the book; late fee: Rs", alice.return_item(book, 3))
        print("Bob returned the magazine; late fee: Rs", bob.return_item(magazine))
    except ValueError as e:
        print("Could not return:", e)

    try:
        print(book.__available)
    except AttributeError as e:
        print("Direct access to __available failed:", e)
    print("Book available:", book.is_available())
    print("Total items created:", LibraryItem.total_items)


if __name__ == "__main__":
    main()
