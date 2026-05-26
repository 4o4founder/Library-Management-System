class Person:
    def __init__(self, person_id, name): # Constructor [cite: 79, 82]
        self.__id = person_id  # Private data member [cite: 47, 58]
        self.__name = name     # Private data member [cite: 47, 59]

    def get_id(self): return self.__id # Getter [cite: 52]
    def get_name(self): return self.__name

    def display_details(self): # For Method Overriding [cite: 64, 66]
        pass

class Student(Person): # Student extends Person [cite: 62]
    def __init__(self, student_id, name, department):
        super().__init__(student_id, name)
        self.department = department # [cite: 25]
        self.borrowed_books = [] # [cite: 26]

    def display_details(self): # Student version [cite: 69]
        print(f"Student ID: {self.get_id()} | Name: {self.get_name()} | Dept: {self.department}")

class Book:
    def __init__(self, book_id, name, author): # [cite: 13, 14, 15]
        self.__book_id = book_id
        self.__book_name = name
        self.__author = author
        self.__status = "Available" # Available/Issued [cite: 16]

    def get_id(self): return self.__book_id
    def get_name(self): return self.__book_name
    def get_status(self): return self.__status
    def set_status(self, status): self.__status = status # [cite: 20]