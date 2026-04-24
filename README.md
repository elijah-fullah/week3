# Library Management System

A comprehensive Python-based Library Management System that allows managing books, members, and borrowing operations.

## Features

- **Book Management**: Add, search, update, and delete books
- **Member Management**: Add, update, and delete members
- **Borrowing System**: Borrow and return books with constraints
- **Search Functionality**: Search books by title or author
- **Validation**: Comprehensive input validation and error handling

## Data Structures Used

- **Books**: Dictionary (ISBN → book details)
- **Members**: List of dictionaries
- **Genres**: Tuple of valid genres

## Installation

1. Ensure you have Python 3.6+ installed
2. Clone or download the project files
3. No additional dependencies required

## Files Structure
library-management-system/
│
├── operations.py # Core library system class and functions
├── demo.py # Demonstration script showing system usage
├── tests.py # Unit tests for all functionality
├── README.md # This file
├── DesignRationale.pdf # Design documentation
└── UML_Diagram.md # UML diagram description for hand-drawing


## Usage

### Interactive Mode
Run the system in interactive mode:
```bash
python operations.py

Demo Script
Run the comprehensive demo:
python demo.py

Unit Tests
Run all unit tests:
python tests.py

Core Functions
Book Operations
add_book(isbn, title, author, genre, total_copies) - Add new book

search_books(search_type, search_term) - Search by title/author

update_book(isbn, field, new_value) - Update book details

delete_book(isbn) - Delete book (if no borrowed copies)

borrow_book(member_id, isbn) - Borrow a book

return_book(member_id, isbn) - Return a borrowed book

Member Operations
add_member(name, email) - Add new member

update_member(member_id, field, new_value) - Update member details

delete_member(member_id) - Delete member (if no borrowed books)

Constraints
Maximum 3 books per member

Cannot delete books with borrowed copies

Cannot delete members with borrowed books

Unique ISBN for books

Unique email for members

Valid genres only (Fiction, Non-Fiction, Sci-Fi, Mystery, Romance, Biography, History)

Example Usage

from operations import LibraryManagementSystem

# Initialize system
library = LibraryManagementSystem()

# Add a book
library.add_book("978-0451524935", "1984", "George Orwell", "Fiction", 5)

# Add a member
library.add_member("Alice Johnson", "alice@email.com")

# Borrow a book
library.borrow_book("M001", "978-0451524935")

# Return a book
library.return_book("M001", "978-0451524935")

Testing
The system includes comprehensive unit tests covering:

Book and member CRUD operations

Borrowing and returning books

Edge cases and error conditions

Validation rules

Run python tests.py to execute all tests.