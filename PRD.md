# CLI Calculator PRD

## Goal
A command-line calculator that supports basic arithmetic, with an accompanying HTML UI.

## Features
- Add, subtract, multiply, divide
- Accept input as: `calc 5 + 3`
- Handle division by zero gracefully
- Show history of last 5 operations

## Implementations

### CLI (`calc.py`)
- Python CLI supporting `+`, `-`, `*`, `/`
- Usage: `python3 calc.py <number> <operator> <number>`
- Division by zero prints an error and exits with code 1
- History persisted to `.calc_history` (JSON), view with `python3 calc.py history`

### Web UI (`index.html`)
- Self-contained single-file HTML/CSS/JS calculator
- Operator input clears the display for the next number (fixed: input was not clearing after operator selection)
- Division by zero displays an inline error message
- History of last 5 operations persisted in `localStorage`; click any entry to recall its result
- Backspace (⌫) and clear (AC) buttons
- Decimal support, results rounded to 2 decimal places

## Out of scope
- GUI, floating point precision beyond 2 decimals
