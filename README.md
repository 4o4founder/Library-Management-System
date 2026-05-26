# 📚 College Library Management System

A robust, Python-based Library Management System built to demonstrate advanced **Object-Oriented Programming (OOP)** concepts. This software manages book inventories, student records, and automated borrowing/returning processes.

---

## 🛠️ Requirements & OOP Implementation

This project strictly adheres to the following architectural requirements:

### 1. The Four Pillars of OOP
* **Encapsulation**: All sensitive data members (like `bookId`, `studentId`, and `name`) are kept **private** and accessed exclusively via **getters** and **setters**.
* **Inheritance**: A parent class `Person` contains common properties like `id` and `name`. The `Student` and `Librarian` classes extend this parent class.
* **Polymorphism**: The `displayDetails()` method is overridden to provide custom outputs for both the Student and Librarian versions.
* **Abstraction**: A `LibraryOperations` interface defines the core methods `issueBook()` and `returnBook()`, which are implemented within the main `Library` class.

### 2. Core Logic & Rules
* **Book Management**: Tracks IDs, names, authors, and availability status (Available / Issued).
* **Student Borrowing Rules**: 
    * A student can borrow a **maximum of 3 books**.
    * The system prevents issuing a book that is **already issued**.
    * Students can **only return books** that are currently in their borrowed list.
* **Exception Handling**: The software gracefully handles errors such as "Book Not Found," "Invalid ID," and "Borrow Limit Exceeded."

---

## 🚀 Functional Flow
The system follows a professional operational lifecycle:
1.  **Add Book**: Librarian adds new inventory.
2.  **View Books**: Display all books and their current status.
3.  **Add Student**: Register new students to the library system.
4.  **Issue Book**: Assign a book to a student while checking all library rules.
5.  **Return Book**: Process returns and update book availability.
6.  **View Student Details**: See a student's profile and their currently borrowed books.

---

## 📂 Project Structure
* `models.py`: Contains the `Person`, `Student`, `Librarian`, and `Book` classes.
* `library.py`: Implements the `LibraryOperations` interface and the business logic.
* `main.py`: The user interface and menu-driven functional flow.

---

## 💻 Installation & Usage
1.  **Open in GitHub Codespaces**: Click the "Code" button and create a new codespace.
2.  **Run the application**:
    ```bash
    python main.py
    ```