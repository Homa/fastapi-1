# define a tuple
from array import array

Array = array[int]

ARRAY: Array = array("i", [1, 2, 3, 4, 5])


Book = tuple[str, str, str]

BOOKS: list[Book] = [
    ("Book One", "Author One", "Category One"),
    ("Book Two", "Author Two", "Category Two"),
    ("Book Three", "Author Three", "Category Three"),
]


def get_book(title: str) -> Book:
    return next((b for b in BOOKS if b[0] == title), None)


# define a list of books
Books = list[Book]

BOOKS: Books = [
    ("Book One", "Author One", "Category One"),
    ("Book Two", "Author Two", "Category Two"),
    ("Book Three", "Author Three", "Category Three"),
]


def get_book(title: str) -> Book:
    return next((b for b in BOOKS if b[0] == title), None)


zoo: list[str] = ["lion", "elephant", "giraffe", "zebra", "monkey"]
del zoo[2]
print(zoo)
zoo.append("panda")
print(zoo)
zoo.pop(0)
print(zoo)
print(zoo[:3])

for animal in zoo:
    print(animal)


# what is difference between list anf tuple in python?
# list is mutable and tuple is immutable
# list is dynamic and tuple is static
# list is slower and tuple is faster
# list is more flexible and tuple is less flexible
# list is more versatile and tuple is less versatile
# list is more versatile and tuple is less versatile

# how both compare with array in python?
# array is mutable and tuple is immutable
# array is dynamic and tuple is static
# array is slower and tuple is faster
# array is more flexible and tuple is less flexible
# array is more versatile and tuple is less versatile
# array is more versatile and tuple is less versatile
