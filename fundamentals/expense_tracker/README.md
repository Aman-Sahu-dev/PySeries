# 💸 Expense Tracker

A beginner-friendly Python CLI project to practise core Python basics.

## Concepts covered

| File | Concepts |
|---|---|
| `models/category.py` | `StrEnum`, enumerations |
| `models/expense.py` | `dataclass`, type hints, `Decimal`, `date` |
| `data/storage.py` | File I/O, `json`, `pathlib.Path`, error handling |
| `data/repository.py` | List comprehensions, filtering, sorting, `max()`, `sum()` |
| `cli/commands.py` | `input()`, `print()`, f-strings, `while` loops, helper functions |
| `cli/app.py` | `match/case` (Python 3.10+), infinite loop, clean exit |

## Project structure

```
expense_tracker/
├── pyproject.toml
└── src/
    └── expense_tracker/
        ├── __init__.py          ← entry point (main)
        ├── models/
        │   ├── category.py      ← StrEnum of categories
        │   └── expense.py       ← dataclass for one expense
        ├── data/
        │   ├── storage.py       ← JSON read/write
        │   └── repository.py    ← CRUD operations
        └── cli/
            ├── app.py           ← menu loop
            └── commands.py      ← one function per command
```

## Run

```bash
# install in editable mode (uv)
uv pip install -e .

# launch
expense-tracker
```

## Data storage

Expenses are saved to `~/.expense_tracker/expenses.json` automatically.

## Commands

| Option | Action |
|---|---|
| 1 | Add a new expense |
| 2 | List all expenses (newest first) |
| 3 | Filter by category or month |
| 4 | Delete an expense by ID |
| 5 | Spending summary with % breakdown |
| 0 | Quit |
