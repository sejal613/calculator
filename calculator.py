#!/usr/bin/env python3
import operator, sys

ops = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
    '%': operator.mod,
    '^': operator.pow
}

def calc(expr: str):
    try:
        # very simple and safe-ish parser for "a op b"
        parts = expr.strip().split()
        if len(parts) != 3:
            return "Enter expression like: 2 + 3"
        a, op, b = parts
        a = float(a); b = float(b)
        if op not in ops:
            return f"Unsupported operator. Use: {', '.join(ops.keys())}"
        if op == '/' and b == 0:
            return "Division by zero!"
        result = ops[op](a, b)
        return result
    except Exception as e:
        return f"Error: {e}"

def repl():
    print("Simple CLI calculator. Type 'quit' or 'exit' to leave.")
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye")
            break
        if line.lower() in ('quit','exit'):
            break
        print(calc(line))

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(calc(" ".join(sys.argv[1:])))
    else:
        repl()
