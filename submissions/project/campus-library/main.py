from book import Book
from ebook import EBook
from library import Library

library = Library("Campus Library")

fluent = Book("Fluent Python", "Luciano Ramalho", 2)
boring = Book("Automate the Boring Stuff", "Al Sweigart", 1)
tricks = EBook("Python Tricks", "Dan Bader", 5)

library.add(fluent)
library.add(boring)
library.add(tricks)

print(library.report())

print(tricks.loan_days())
print(library.find("Unknown"))
