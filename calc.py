#!/usr/bin/env python3
# 2026-06-10

import sys
import json
import os

HISTORY_FILE = os.path.join(os.path.dirname(__file__), ".calc_history")
HISTORY_LIMIT = 5


def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE) as f:
            return json.load(f)
    return []


def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history[-HISTORY_LIMIT:], f)


def calculate(a, op, b):
    a, b = float(a), float(b)
    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            print("Error: division by zero!")
            sys.exit(1)
        result = a / b
    else:
        print(f"Error: unknown operator '{op}'")
        sys.exit(1)
    return round(result, 2)


def show_history(history):
    if not history:
        print("No history yet.")
        return
    for entry in history:
        print(entry)


def main():
    args = sys.argv[1:]

    if not args:
        print("Usage: calc <number> <+|-|*|/> <number>")
        print("       calc history")
        sys.exit(1)

    if args[0] == "history":
        show_history(load_history())
        return

    if len(args) != 3:
        print("Usage: calc <number> <+|-|*|/> <number>")
        sys.exit(1)

    a, op, b = args
    result = calculate(a, op, b)
    expression = f"{a} {op} {b} = {result}"
    print(result)

    history = load_history()
    history.append(expression)
    save_history(history)


if __name__ == "__main__":
    main()
