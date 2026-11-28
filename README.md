# PyEqSolver

A zero-dependency Python solver for systems of linear equations using **Gaussian elimination (Reduced Row Echelon Form)** with partial pivoting, exact rational arithmetic, configurable decimal precision, and structured JSON output.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library%20Only-brightgreen)

---

## Features

- **Partial Pivoting:** Selects the largest absolute pivot in each column during row reduction to minimize floating-point rounding error and avoid division by zero.
- **Exact Arithmetic (`--exact`):** Runs the same Gaussian elimination algorithm using Python's `fractions.Fraction`, preserving exact rational values (e.g., `"1/3"` instead of `0.3333333333333333`) and supporting fractional inputs like `2/3x`.
- **Precision Control (`--precision`):** Rounds floating-point solutions to a specified number of decimal places at export time while keeping full precision during elimination.
- **Command-Line Interface:** Configure input paths, output paths, exact mode, and output precision directly from the terminal.
- **Strict Input Validation & Edge-Case Handling:** Catches malformed syntax, trailing/consecutive operators, invalid coefficients or variable names, non-finite values, empty/comment-only files, inline comments, tabs, redundant equations, underdetermined systems, and inconsistent systems.
- **Structured JSON Output:** Exports solutions, system metadata, and detailed error reports in a consistent JSON schema.

---

## Project Structure

```text
PyEqSolver/
├── pyeqsolver/
│   ├── __init__.py
│   ├── parser.py        # EquationParser: text file -> augmented matrix
│   ├── solver.py        # GaussianSolver: RREF with partial pivoting
│   ├── exporter.py      # JSONExporter: formats & writes JSON results/errors
│   └── exceptions.py    # Custom exception hierarchy (PyEqSolverError)
├── data/
│   ├── input_equations.txt
│   └── solution.json
├── main.py              # CLI entry point
└── README.md
```

---

## Getting Started

### Prerequisites

- **Python 3.10 or higher** (uses standard library modules only — no external packages required).

### Installation

```bash
git clone [https://github.com/](https://github.com/)<your-username>/PyEqSolver.git
cd PyEqSolver
```

---

## Usage

Run the solver from the command line via `main.py`:

```bash
# Default float mode (reads data/input_equations.txt, writes data/solution.json)
python main.py

# Exact rational arithmetic mode (outputs fractions like "1/3")
python main.py --exact

# Floating-point mode rounded to 4 decimal places
python main.py --precision 4

# Custom input and output file paths
python main.py -i path/to/equations.txt -o path/to/output.json --exact
```

### CLI Options

| Flag | Short | Default | Description |
| :--- | :--- | :--- | :--- |
| `--input` | `-i` | `data/input_equations.txt` | Path to the input equations file. |
| `--output` | `-o` | `data/solution.json` | Path to write the JSON output file. |
| `--exact` | — | `False` | Solve using exact `fractions.Fraction` arithmetic. Mutually exclusive with `--precision`. |
| `--precision` | `-p` | `None` | Non-negative integer specifying decimal places for float output. Mutually exclusive with `--exact`. |

---

## Input File Format

Write one linear equation per line in standard form ($Ax = b$):

```text
# Example system of linear equations
3x + y = 2
x - y = -2/3   # inline comments are supported
```

### Formatting Rules

- **Coefficients:** Integers (`3`), decimals (`0.5`), or fractions (`1/3`, `-2/3`). Implicit `1` and `-1` (e.g., `x`, `-y`) and explicit multiplication (`2*x`) are supported.
- **Variables:** Must start with a letter or underscore and contain only alphanumeric characters and underscores (e.g., `x`, `x1`, `var_a`). Repeated variables on the same line are automatically combined.
- **Whitespace & Comments:** Spaces, tabs, blank lines, full-line `#` comments, and inline `#` comments are ignored.
- **Right-Hand Side:** Must be a single finite numeric constant (integer, decimal, or fraction).

---

## Output Format

### Success — Exact Mode (`--exact`)

```json
{
  "status": "SUCCESS",
  "system_info": {
    "num_variables": 2,
    "num_equations": 2,
    "exact": true
  },
  "solution": {
    "x": "1/3",
    "y": "1"
  }
}
```

### Success — Precision Mode (`--precision 4`)

```json
{
  "status": "SUCCESS",
  "system_info": {
    "num_variables": 2,
    "num_equations": 2,
    "exact": false,
    "precision": 4
  },
  "solution": {
    "x": 0.3333,
    "y": 1.0
  }
}
```

### Error Output

When parsing, file lookup, or solving fails, the error is captured and written to the output JSON:

```json
{
  "status": "ERROR",
  "error_type": "InconsistentSystemException",
  "message": "The system has no solution (row reduces to 0 = 5.0)"
}
```

---

## Error Handling

| Exception | Cause |
| :--- | :--- |
| `FileNotFoundError` | The specified input file path does not exist. |
| `InvalidFileFormatException` | Invalid characters, missing/multiple `=`, empty LHS/RHS, consecutive or trailing operators, malformed numbers, invalid variable names, or empty/comment-only file. |
| `DimensionMismatchException` | Fewer equations than variables. |
| `InconsistentSystemException` | System has no solution (a row reduces to $0 = c$ with $c \neq 0$). |
| `InfiniteSolutionsException` | Matrix rank is less than the number of variables (dependent/redundant equations). |

---

## Python API Usage

You can also use the modules directly in Python:

```python
from pyeqsolver import EquationParser, GaussianSolver, JSONExporter

parser = EquationParser("data/input_equations.txt", exact=True)
matrix, variables = parser.parse()

solver = GaussianSolver(matrix=matrix, variables=variables, exact=True)
solutions = solver.solve()

exporter = JSONExporter("data/solution.json")
exporter.save(solutions=solutions, metadata=solver.get_metadata())
```

---

## Author

**Ali Tarek Abd El-Wahab**
