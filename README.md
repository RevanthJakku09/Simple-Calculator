# Simple Calculator (Python OOP Project)

A command-line calculator built to practice core Python concepts: **Object-Oriented Programming, file handling, and error handling**. It performs basic arithmetic, keeps a running history of calculations, and persists that history to a file between sessions.

## Features

- **Basic Operations** — Add, Subtract, Multiply, Divide
- **Calculation History** — Every result is saved and can be viewed anytime during the session
- **Persistent Storage** — History is written to `calc_history.txt` so it survives after you close the program
- **Input Validation** — Keeps prompting until a valid number is entered
- **Error Handling** — Gracefully handles division by zero and invalid input without crashing
- **Menu-Driven Interface** — Simple numbered menu loop for easy navigation

## Concepts Practiced

| Concept | Where it's used |
|---|---|
| Classes & Objects | `Calculator` class encapsulates all logic |
| Encapsulation | Methods like `add`, `sub`, `mul`, `div` grouped inside the class |
| File Handling | `load_history()` and `save_history()` read/write to a `.txt` file |
| Exception Handling | `try/except` for `ValueError` (bad input) and `ZeroDivisionError` |
| Loops & Control Flow | `while True` loops for menu and input validation |
| String Formatting | f-strings used to build readable history records |

## How It Works

1. On startup, the calculator loads any existing history from `calc_history.txt`.
2. You choose an operation from the menu (Add, Subtract, Multiply, Divide).
3. You're prompted for two numbers — invalid entries are rejected until a valid number is given.
4. The result is displayed and added to the in-memory history.
5. You can view all calculations performed so far at any point.
6. On exit, the full history is saved to disk.

## Getting Started

### Prerequisites
- Python 3.x installed on your system

### Run the Program
```bash
python calculator.py
```

### Example Session
```
Simple Calculator
1. ADD
2. SUBTRACT
3. MULTIPLY
4. DIVIDE
5. SHOW HISTORY
6. EXIT
Choose an Option: 1
Enter First number: 5
Enter Second number: 3
Result: 8.0
```

## Project Structure
```
simple-calculator/
├── calculator.py       # Main program
├── calc_history.txt    # Auto-generated file storing calculation history
└── README.md
```

## Future Improvements

- Add support for more operations (modulus, exponentiation, square root)
- Add option to clear history
- Add unit tests for each operation
- Package as an installable CLI tool

## License

This project is open source and available for learning purposes.
