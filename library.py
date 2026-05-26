from abc import ABC, abstractmethod

class LibraryOperations(ABC): # Abstract class/Interface [cite: 72, 115]
    @abstractmethod
    def issue_book(self, student, book): pass
    @abstractmethod
    def return_book(self, student, book): pass

class Library(LibraryOperations): # Implement in Library [cite: 78]
    def __init__(self):
        self.books = {}
        self.students = {}

    def issue_book(self, student_id, book_id):
        # Exception Handling [cite: 83, 85, 86, 87]
        if book_id not in self.books: raise Exception("Book not found")
        book = self.books[book_id]
        student = self.students[student_id]

        if book.get_status() == "Issued": raise Exception("Book already issued") # [cite: 102]
        if len(student.borrowed_books) >= 3: raise Exception("Student limit reached") # [cite: 101]

        book.set_status("Issued")
        student.borrowed_books.append(book)
        print(f"Book '{book.get_name()}' issued to {student.get_name()}.")