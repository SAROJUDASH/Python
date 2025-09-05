#Library Management System Classes: Book, Library. Add methods to add_book, remove_book, search_book.
# Use inheritance for different book types (e.g., EBook).
# class Book:
#     def __init__(self,name,author,pages):
#         self.name = name
#         self.author = author
#         self.pages = pages

#     def __str__(self):
#         return f"{self.name} is being called."
    

# class Ebook(Book):
#     def __init__(self, name, author, pages,file_size):
#         super().__init__(name, author, pages)
#         self.file_size = file_size


# class Library:
#     books = []
#     def add_book(self,book) :
#         self.books.append(book.name)
#         print(self.books)
         
#     def remove_book(self,book) :
#         for i in self.books:
#             if i == book:
#                 print("Book found")
#                 print (self.books)
#                 self.books.remove(book)
#                 print("Book removed")
#                 print (self.books)
#                 break
#         else:
#             print("Book not found")

 
#     def search_book(self,book) :
#         for i in self.books:
#             if i == book:
#                 print (f"Book found at index {self.books.index(book)}")
#                 break
#         else:
#             print("Book not found")    

# book1 = Book("Harry Potter", "Saroj Udash",105)
# print(book1)
# ebook1 = Ebook("Spiderman","Sugam",123,"15mb")
# print(ebook1)

# l1 = Library()
# l1.add_book(book1)
# l1.add_book(ebook1)

# book_name = input("Enter the name of book to removed:")
# l1.remove_book(book_name)

# book_name = input("Enter the name of book to search:")
# l1.search_book(book_name)


#task update lms program using loops file-handling exception-handling
#Explore about numpy
class Book:
    def __init__(self, name, author, pages):
        self.name = name
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{self.name} by {self.author}, {self.pages} pages"


class Ebook(Book):
    def __init__(self, name, author, pages, file_size):
        super().__init__(name, author, pages)
        self.file_size = file_size

    def __str__(self):
        return f"{self.name} by {self.author}, {self.pages} pages, File Size: {self.file_size}"


class Library:
    def __init__(self):
        self.books = []  

    def add_book(self, book):
        self.books.append(book.name)
        print(f"'{book.name}' added.")

    def remove_book(self, book_name):
        if book_name in self.books:
            self.books.remove(book_name)
            print(f"'{book_name}' removed.")
        else:
            print("Book not found")

    def search_book(self, book_name):
        if book_name in self.books:
            print(f"Book found at index {self.books.index(book_name)}")
        else:
            print("Book not found")


    def save_books(self, filename):
        try:
            f = open(filename, "w") 
            for book in self.books:
                f.write(book + "\n")
            f.close()
            print("Books saved successfully!")
        except Exception as e:
            print("Error while saving:", e)

    def load_books(self, filename):
        try:
            f = open(filename, "r") 
            self.books = [line.strip() for line in f.readlines()]
            f.close()
            print("Books loaded successfully!")
        except FileNotFoundError:
            print("File not found, starting with empty library.")
        except Exception as e:
            print(e)



book1 = Book("Harry Potter", "Saroj Udash", 105)
ebook1 = Ebook("Spiderman", "Sugam", 123, "15MB")


l1 = Library()
l1.load_books("library.txt")

while True:
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Search Book")
    print("4. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        print("Which book to add? (1=Harry Potter, 2=Spiderman)")
        ch = input("Enter choice: ")
        if ch == "1":
            l1.add_book(book1)
        elif ch == "2":
            l1.add_book(ebook1)
        else:
            new_book = input("Enter custom book name: ")
            l1.add_book(Book(new_book, "Unknown", 0))
    elif choice == "2":
        book_name = input("Enter book name to remove: ")
        l1.remove_book(book_name)
    elif choice == "3":
        book_name = input("Enter book name to search: ")
        l1.search_book(book_name)
    elif choice == "4":
        l1.save_books("library.txt")
        print("Exiting.....")
        break
    else:
        print("Invalid choice, try again.")

