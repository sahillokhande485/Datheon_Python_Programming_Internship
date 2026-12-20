# 🎮 Hangman Game – Python

## 📌 Project Overview

Hangman is a terminal-based word guessing game developed using Python as part of the **Datheon Python Programming Internship**.

In this game, the computer randomly selects a hidden word from an external text file. The player must guess the word one letter at a time within six incorrect attempts. An ASCII Hangman drawing updates after every incorrect guess.

## 🎯 Objectives

- Understand Python programming fundamentals.
- Implement loops, conditional statements, and functions.
- Practice lists and sets.
- Use the random module for word selection.
- Handle and validate user input.
- Perform file handling using a text file.

## 🛠️ Technologies Used

- **Programming Language:** Python 3
- **Editor:** Visual Studio Code
- **Module:** random
- **File Handling:** Python built-in functions

## ✨ Features

- Random word selection using `random.choice()`.
- Hidden word displayed using underscores.
- Six incorrect attempts allowed.
- Seven progressive ASCII Hangman stages.
- Tracks previously guessed letters using a set.
- Prevents duplicate guesses and unnecessary penalty deductions.
- Validates user input.
- Displays victory and defeat messages.
- Allows the player to restart the game.

## 📂 Project Structure

```text
Task-1-Hangman/
│
├── hangman.py
├── words.txt
└── README.md
```

## ⚙️ Installation and Execution

### Step 1: Install Python

Download and install Python 3 from:

https://www.python.org/downloads/

### Step 2: Clone the Repository

```bash
git clone https://github.com/USERNAME/Datheon_Python_Programming_Internship.git
```

Replace `USERNAME` with your GitHub username.

### Step 3: Navigate to the Project Folder

```bash
cd Datheon_Python_Programming_Internship/Task-1-Hangman
```

### Step 4: Run the Game

```bash
python hangman.py
```

## 🎮 How to Play

1. Run the Python program.
2. The computer randomly selects a word.
3. Enter one alphabet letter at a time.
4. Correct guesses reveal the letters.
5. Incorrect guesses reduce the remaining attempts.
6. Avoid repeating previously guessed letters.
7. Guess the complete word within six incorrect attempts to win.

## 📸 Sample Output

```text
===== WELCOME TO HANGMAN =====

Guess the hidden word letter by letter.
You have exactly 6 incorrect attempts.

Word: _ _ _ _ _

Enter a letter: a

Correct guess!

Word: _ A _ _ _

Attempts remaining: 6

CONGRATULATIONS!
YOU WON!
```

## 🧠 Python Concepts Applied

- Variables and Data Types
- Lists and Sets
- Functions
- While and For Loops
- Conditional Statements
- Random Module
- File Handling
- Exception Handling
- Input Validation

## 📈 Learning Outcomes

Through this project, I gained practical experience in Python programming, algorithm implementation, file handling, user input validation, and developing interactive command-line applications.

## 👨‍💻 Internship Information

**Internship:** Datheon Python Programming Internship

**Project:** Task 1 – Hangman Game

**Status:** Completed

---

⭐ Developed as part of my Python Programming Internship learning journey.