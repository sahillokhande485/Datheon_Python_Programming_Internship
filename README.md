# Datheon Python Programming Internship

## About This Repository

Welcome to my **Datheon Python Programming Internship** repository!

This repository contains four Python projects developed as part of the Datheon Python Programming Internship.

The objective of these projects is to apply Python programming concepts to practical problems, improve logical thinking, and gain hands-on experience in software development.

The projects cover Python fundamentals, data management, file automation, CSV handling, regular expressions, and chatbot development.

---

## Projects Overview

### 1. Hangman Game

**Folder:** `Task-1-Hangman/`

A command-line word guessing game developed using Python. Players guess letters to identify a hidden word within a limited number of attempts.

**Features:**
- Random word selection.
- Letter-by-letter guessing.
- Tracks previously guessed letters.
- Limited attempts.
- Win and lose conditions.
- Interactive command-line interface.

**Concepts Used:**
- Python fundamentals
- Loops and conditional statements
- Strings and lists
- Random module
- Functions

---

### 2. Stock Portfolio Tracker

**Folder:** `Task-2-Stock-Portfolio-Tracker/`

A modular, menu-driven Python application designed to manage stock portfolio information, record transactions, perform calculations, and generate portfolio summaries.

**Features:**
- Portfolio management.
- Stock constituent data handling.
- Transaction record management.
- Portfolio calculations.
- CSV-based data storage.
- Input validation.
- Portfolio summary and reports.

**Project Structure:**

```text
Task-2-Stock-Portfolio-Tracker/
│
├── .gitignore
├── calculations.py
├── constituents.csv
├── csv_handler.py
├── main.py
├── portfolio.py
├── portfolio_summary.csv
├── README.md
├── transactions.csv
├── validation.py
│
└── screenshots/
    ├── main-menu.png
    ├── portfolio.png
    ├── report.png
    └── summary.png
```

**Main Python Modules:**

| File | Description |
|---|---|
| `main.py` | Main application and menu |
| `portfolio.py` | Portfolio operations |
| `calculations.py` | Financial calculations |
| `csv_handler.py` | CSV file operations |
| `validation.py` | Input validation |

**Data Files:**
- `constituents.csv` – Portfolio constituent data.
- `transactions.csv` – Transaction records.
- `portfolio_summary.csv` – Portfolio summary information.

**Concepts Used:**
- Python modular programming
- Functions and modules
- CSV file handling
- Data validation
- File handling
- Financial calculations

---

### 3. Automated File Organizer

**Folder:** `Task-3-File-Organizer/`

A Python-based file management utility that automatically organizes files into separate folders based on their file extensions.

**Features:**
- Automatic file categorization.
- Creates folders when required.
- Moves files into appropriate folders.
- Handles duplicate filenames.
- Error handling.
- Activity logging.

**Project Structure:**

```text
Task-3-File-Organizer/
│
├── organizer.py
├── config.py
├── file_handler.py
├── logger.py
├── README.md
├── .gitignore
│
├── test_files/
│
└── logs/
```

**Main Python Modules:**

| File | Description |
|---|---|
| `organizer.py` | Main file organizer |
| `config.py` | File category configuration |
| `file_handler.py` | File processing and movement |
| `logger.py` | Activity and error logging |

**Concepts Used:**
- OS module
- Shutil module
- File and directory handling
- Exception handling
- Modular programming
- Logging

---

### 4. Rule-Based Customer Support Chatbot

**Folder:** `Task-4-Customer-Support-Chatbot/`

A rule-based customer support chatbot developed using Python. It identifies user queries through keyword matching and regular expressions and provides relevant answers using a JSON dataset.

**Features:**
- Greeting detection.
- Keyword-based FAQ matching.
- Regular expression processing.
- Business hours information.
- Internship project submission guidance.
- Certificate-related information.
- Fallback responses for unknown questions.
- Exit commands (`bye`, `exit`, `quit`).
- JSON file error handling.

**Project Structure:**

```text
Task-4-Customer-Support-Chatbot/
│
├── chatbot.py
├── faq.json
├── README.md
└── .gitignore
```

**Concepts Used:**
- Python programming
- JSON data handling
- Regular expressions
- String processing
- Keyword matching
- Exception handling
- Conversational state management

---

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| JSON | FAQ data storage |
| CSV | Structured data storage |
| Regular Expressions | Pattern matching and text processing |
| OS Module | File and directory operations |
| Shutil | File movement |
| pathlib | File path handling |
| Git | Version control |
| GitHub | Source code hosting |

---

## Complete Repository Structure

```text
Datheon_Python_Programming_Internship/
│
├── Task-1-Hangman/
│   └── README.md
│
├── Task-2-Stock-Portfolio-Tracker/
│   ├── .gitignore
│   ├── calculations.py
│   ├── constituents.csv
│   ├── csv_handler.py
│   ├── main.py
│   ├── portfolio.py
│   ├── portfolio_summary.csv
│   ├── README.md
│   ├── transactions.csv
│   ├── validation.py
│   └── screenshots/
│       ├── main-menu.png
│       ├── portfolio.png
│       ├── report.png
│       └── summary.png
│
├── Task-3-File-Organizer/
│   ├── organizer.py
│   ├── config.py
│   ├── file_handler.py
│   ├── logger.py
│   ├── README.md
│   ├── .gitignore
│   ├── test_files/
│   └── logs/
│
├── Task-4-Customer-Support-Chatbot/
│   ├── chatbot.py
│   ├── faq.json
│   ├── README.md
│   └── .gitignore
│
└── README.md
```

*Note: This structure highlights the main project files. Some folders may contain additional files.*

---

## Installation and Usage

### Prerequisites

- Python 3 installed on your system.
- Git installed (optional, for cloning the repository).

### 1. Clone the Repository

```bash
git clone https://github.com/sahillokhande485/Datheon_Python_Programming_Internship.git
```

### 2. Navigate to the Repository

```bash
cd Datheon_Python_Programming_Internship
```

### 3. Run a Project

Navigate to the required task folder and execute its Python file.

**Example – Customer Support Chatbot:**

```bash
cd Task-4-Customer-Support-Chatbot
python chatbot.py
```

For other projects, refer to their individual README files for execution instructions.

---

## Learning Outcomes

Through these internship projects, I gained practical experience in:

- Python programming fundamentals.
- Problem-solving and logical thinking.
- Functions, modules, and modular programming.
- File handling and automation.
- Working with CSV and JSON data.
- Regular expressions and text processing.
- Data validation and exception handling.
- Building command-line applications.
- Git and GitHub version control.
- Writing organized and maintainable code.

---

## Future Improvements

Possible improvements for these projects include:

- Adding graphical user interfaces.
- Integrating database systems.
- Improving data visualization and reporting.
- Enhancing chatbot intent recognition.
- Adding automated testing.
- Improving application performance and usability.

---

## Author

**Sahil Lokhande**

- GitHub: [@sahillokhande485](https://github.com/sahillokhande485)
- Repository: [Datheon Python Programming Internship](https://github.com/sahillokhande485/Datheon_Python_Programming_Internship)

---

## Internship Information

**Organization:** Datheon

**Program:** Python Programming Internship

**Domain:** Python Programming

---

Thank you for visiting my repository!

Feel free to explore the individual projects and their source code.