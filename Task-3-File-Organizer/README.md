# Automated File Organizer and Cleanup Utility

**Internship:** Datheon Python Programming Internship  
**Task:** Task 3 – Automated File Organizer  
**Language:** Python

## Project Description

The Automated File Organizer is a Python application that automatically organizes files into separate folders based on their file extensions.

It uses Python's `os`, `shutil`, `pathlib`, and `logging` modules to scan files, create category folders, move files safely, and record application activities.

## Features

- Automatically identifies file types using extensions.
- Organizes documents, images, videos, audio, archives, and programming files.
- Creates category folders automatically.
- Preview mode to check file movements before execution.
- Uses `shutil.move()` to move files.
- Prevents filename conflicts by generating unique filenames.
- Handles permission and operating system errors.
- Maintains an application log.
- Displays a final execution summary.

## Technologies Used

- Python
- os
- shutil
- pathlib
- logging

## Project Structure

```text
Task-3-File-Organizer/
│
├── organizer.py
├── config.py
├── file_handler.py
├── logger.py
├── README.md
│
├── test_files/
│   ├── Documents/
│   ├── Images/
│   ├── Videos/
│   ├── Archives/
│   └── Code/
│
└── logs/
    └── organizer.log
```

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python organizer.py
```

5. Select an option:

- Option 1: Preview file organization.
- Option 2: Organize files.
- Option 3: Exit.

## Testing

The application was tested using six sample files:

| File | Category |
|---|---|
| notes.pdf | Documents |
| report.docx | Documents |
| photo.jpg | Images |
| video.mp4 | Videos |
| project.zip | Archives |
| program.py | Code |

**Test Results:**
- Files identified: 6
- Files moved: 6
- Files skipped: 0
- Errors: 0

## Python Documentation

https://docs.python.org/3/library/shutil.html

## Author

Datheon Python Programming Internship Participant