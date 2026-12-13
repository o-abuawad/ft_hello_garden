# Growing Code — Python Module 00

An introductory Python project exploring core syntax, expressions, control flow, recursion, and static type annotations through community garden data scenarios[cite: 1, 2, 16].

## Project Structure

```text
.
├── ex0/
│   └── ft_hello_garden.py
├── ex1/
│   └── ft_garden_name.py
├── ex2/
│   └── ft_plot_area.py
├── ex3/
│   └── ft_harvest_total.py
├── ex4/
│   └── ft_plant_age.py
├── ex5/
│   └── ft_water_reminder.py
├── ex6/
│   ├── ft_count_harvest_iterative.py
│   └── ft_count_harvest_recursive.py
└── ex7/
    └── ft_seed_inventory.py

```

## Exercises Overview

| Exercise | File(s) | Description | Key Concepts |
| --- | --- | --- | --- |
| **00** | `ex0/ft_hello_garden.py` | Displays a welcome message to the garden community.

 | Basic functions, `print()`

 |
| **01** | `ex1/ft_garden_name.py` | Prompts for a garden name and prints a fixed status message.

 | User input (`input()`), string formatting

 |
| **02** | `ex2/ft_plot_area.py` | Calculates and displays the area of a rectangular garden plot.

 | Type casting (`int()`), arithmetic expressions

 |
| **03** | `ex3/ft_harvest_total.py` | Sums vegetable harvest weights across three separate days.

 | Accumulators, sequential I/O

 |
| **04** | `ex4/ft_plant_age.py` | Checks whether a plant is older than 60 days and ready for harvest.

 | Conditional statements (`if`/`else`)

 |
| **05** | `ex5/ft_water_reminder.py` | Alerts when more than 2 days have passed since last watering.

 | Comparison operators, branching

 |
| **06** | `ex6/ft_count_harvest_iterative.py`<br>

<br>`ex6/ft_count_harvest_recursive.py` | Counts days from `1` up to harvest day using both iteration and recursion.

 | `for` loops with `range()`, recursive helper functions

 |
| **07** | `ex7/ft_seed_inventory.py` | Formats seed inventory reports by unit type (`packets`, `grams`, `area`).

 | Type hints (`str`, `int`, `None`), string methods (`.capitalize()`)

 |

## Usage & Testing

Each module exposes a standalone function without top-level execution blocks (`if __name__ == "__main__":`). You can test individual functions directly from an interactive Python 3.10+ session:

```bash
python3 -c "from ex0.ft_hello_garden import ft_hello_garden; ft_hello_garden()"
python3 -c "from ex7.ft_seed_inventory import ft_seed_inventory; ft_seed_inventory('tomato', 15, 'packets')"

```

## Code Quality & Linting

All files adhere to **PEP 8** guidelines enforced via `flake8` and static type checking via `mypy` (Exercise 07):

```bash
flake8 ex*/*
mypy ex7/ft_seed_inventory.py

```
