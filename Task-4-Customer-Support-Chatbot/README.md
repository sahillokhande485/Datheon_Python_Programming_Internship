# Task 4: Rule-Based Customer Support Chatbot

**Internship:** Datheon Python Programming Internship  
**Task:** Customer Support Chatbot  
**Language:** Python 3

## Project Description

This project is a rule-based customer support chatbot developed using Python. It answers frequently asked questions using keyword matching and regular expressions.

The chatbot uses the provided JSON dataset (`faq.json`) to identify greetings and answer customer questions about business hours, internship project submission, and certificates.

## Features

- Greeting detection.
- FAQ matching using keywords.
- Regular expression-based text processing.
- Multiple FAQ matching.
- Business hours information.
- Internship project submission guidance.
- Certificate information.
- Fallback response for unknown questions.
- Exit commands: `bye`, `exit`, and `quit`.
- Error handling for missing or invalid JSON files.

## Technologies Used

- Python 3
- JSON
- Regular Expressions (`re`)
- pathlib

## Project Structure

```text
Task-4-Customer-Support-Chatbot/
│
├── chatbot.py
├── faq.json
├── README.md
└── .gitignore
```

## How to Run

1. Install Python 3.
2. Open the project folder in the terminal.
3. Run the following command:

```bash
python chatbot.py
```

4. Enter your questions in the terminal.
5. Type `bye`, `exit`, or `quit` to close the chatbot.

## Sample Questions

- Hello
- What are your hours of operation?
- How do I submit my internship project?
- When will I receive my certificate?
- What is the weather today?

## Testing

The chatbot was tested successfully for:

- Greeting detection.
- All three FAQ responses.
- Unknown-question fallback.
- Exit commands.
- JSON file loading.

## Expected Output

The chatbot provides relevant answers from the supplied FAQ dataset. If it cannot identify a question, it displays a fallback message suggesting supported topics.

## Conclusion

This project demonstrates basic chatbot development using Python, JSON, regular expressions, keyword matching, and conversational state management.