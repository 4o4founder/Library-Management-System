# 📚 College Library Management System

A robust, Python-based Library Management System built to demonstrate advanced **Object-Oriented Programming (OOP)** concepts. [cite_start]This software manages book inventories, student records, and automated borrowing/returning processes[cite: 3, 4].

---

## 🛠️ Requirements & OOP Implementation

This project strictly adheres to the following architectural requirements:

### 1. The Four Pillars of OOP
* [cite_start]**Encapsulation**: All sensitive data members (like `bookId`, `studentId`, and `name`) are kept **private** and accessed exclusively via **getters** and **setters**[cite: 46, 47, 51].
* [cite_start]**Inheritance**: A parent class `Person` contains common properties like `id` and `name`[cite: 55, 56, 57]. [cite_start]The `Student` and `Librarian` classes extend this parent class[cite: 61, 62].
* [cite_start]**Polymorphism**: The `displayDetails()` method is overridden to provide custom outputs for both the Student and Librarian versions[cite: 63, 64, 69, 70].
* [cite_start]**Abstraction**: A `LibraryOperations` interface defines the core methods `issueBook()` and `returnBook()`, which are implemented within the main `Library` class[cite: 71, 72, 74, 78].

### 2. Core Logic & Rules
* [cite_start]**Book Management**: Tracks IDs, names, authors, and availability status (Available / Issued)[cite: 11, 12, 16].
* **Student Borrowing Rules**: 
    * [cite_start]A student can borrow a **maximum of 3 books**[cite: 101].
    * [cite_start]The system prevents issuing a book that is **already issued**[cite: 102].
    * [cite_start]Students can **only return books** that are currently in their borrowed list[cite: 104].
* [cite_start]**Exception Handling**: The software gracefully handles errors such as "Book Not Found," "Invalid ID," and "Borrow Limit Exceeded"[cite: 83, 85, 87, 88].

---

## 🚀 Functional Flow
[cite_start]The system follows a professional operational lifecycle[cite: 89, 90]:
1.  [cite_start]**Add Book**: Librarian adds new inventory[cite: 91].
2.  [cite_start]**View Books**: Display all books and their current status[cite: 92].
3.  [cite_start]**Add Student**: Register new students to the library system[cite: 93].
4.  [cite_start]**Issue Book**: Assign a book to a student while checking all library rules[cite: 94].
5.  [cite_start]**Return Book**: Process returns and update book availability[cite: 95].
6.  [cite_start]**View Student Details**: See a student's profile and their currently borrowed books[cite: 96].

---

## 📂 Project Structure
* [cite_start]`models.py`: Contains the `Person`, `Student`, `Librarian`, and `Book` classes[cite: 40].
* [cite_start]`library.py`: Implements the `LibraryOperations` interface and the business logic[cite: 78].
* [cite_start]`main.py`: The user interface and menu-driven functional flow[cite: 90].

---

## 💻 Installation & Usage
1.  **Open in GitHub Codespaces**: Click the "Code" button and create a new codespace.
2.  **Run the application**:
    ```bash
    python main.py
    ```