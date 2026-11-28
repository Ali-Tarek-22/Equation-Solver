import math
import re
import string
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from .exceptions import InvalidFileFormatException

Number = float | Fraction


class EquationParser:
    VALID_CHARS = set(string.ascii_letters + string.digits + "-+*=_./")
    VALID_VARIABLES = set(string.ascii_letters + string.digits + "_")

    def __init__(self, file_path, exact: bool = False):
        """Initialize the EquationParser with the path to the input file.

        Args:
            file_path (str | Path): Path to the file containing the system of linear equations.
            exact (bool): If True, parse numbers as fractions.Fraction instead of float.
        """
        self.file_path = Path(file_path)
        self.exact = exact

    def parse(self) -> tuple[list[list[Number]], list[str]]:
        """Parse the input file and convert its equations into an augmented matrix."""
        self.equations = self._read_file()
        return self._parse_lines()

    

    def _parse_lines(self) -> tuple[list[list[Number]], list[str]]:
        """Parse the equations and construct the augmented matrix."""
        zero: Number = Fraction(0) if self.exact else 0.0
        one: Number = Fraction(1) if self.exact else 1.0

        variables: list[str] = []
        results: list[Number] = []
        matrix: list[list[Number]] = []

        for line_num, raw_line in enumerate(self.equations, start=1):
            line = re.sub(r"\s+", "", raw_line.split("#", 1)[0])
            if not line:
                continue

            for char in line:
                if char not in self.VALID_CHARS:
                    raise InvalidFileFormatException(
                        f"Line {line_num}: Invalid character '{char}' in {line}"
                    )

            split_line = line.split("=")
            if len(split_line) != 2:
                raise InvalidFileFormatException(
                    f"Line {line_num}: Expected exactly one '=' in {line}"
                )
            left_str, right_str = split_line

            left = [s for s in re.split(r"(\+|\-)", left_str) if s]
            if not left:
                raise InvalidFileFormatException(f"Line {line_num}: Empty LHS in {line}")

            coef_var: dict[str, Number] = defaultdict(lambda: zero)
            negative = False
            last_operator = False

            for segment in left:
                if segment in ("+", "-"):
                    if last_operator:
                        raise InvalidFileFormatException(
                            f"Line {line_num}: Consecutive operators in {line}"
                        )
                    last_operator = True
                    negative = segment == "-"
                    continue

                last_operator = False
                j = 0

                coeff_str = ""
                while j < len(segment) and (segment[j].isdigit() or segment[j] in "./"):
                    coeff_str += segment[j]
                    j += 1

                if j == len(segment):
                    raise InvalidFileFormatException(
                        f"Line {line_num}: Missing variable in term '{segment}' in {line}"
                    )

                coeff = (
                    self._parse_number(coeff_str, line_num, line, "coefficient")
                    if coeff_str
                    else one
                )
                if negative:
                    coeff = -coeff

                if segment[j] == "*":
                    if not coeff_str:
                        raise InvalidFileFormatException(
                            f"Line {line_num}: Missing coefficient before '*' in {line}"
                        )
                    j += 1
                    if j == len(segment):
                        raise InvalidFileFormatException(
                            f"Line {line_num}: Missing variable after '*' in {line}"
                        )

                variable = segment[j:]
                if variable[0].isdigit() or any(c not in self.VALID_VARIABLES for c in variable):
                    raise InvalidFileFormatException(
                        f"Line {line_num}: Invalid variable name '{variable}' in {line}"
                    )

                if variable not in variables:
                    variables.append(variable)
                    for row in matrix:
                        row.append(zero)

                coef_var[variable] += coeff

            if last_operator:
                raise InvalidFileFormatException(
                    f"Line {line_num}: Trailing operator on LHS in {line}"
                )

            if not right_str:
                raise InvalidFileFormatException(f"Line {line_num}: Empty RHS in {line}")

            rhs_val = self._parse_number(right_str, line_num, line, "RHS")
            matrix.append([coef_var[var] for var in variables])
            results.append(rhs_val)

        if not matrix or not variables:
            raise InvalidFileFormatException("Empty file or comments only")

        for row, rhs in zip(matrix, results):
            row.append(rhs)

        return matrix, variables

    def _parse_number(self, raw: str, line_num: int, line: str, label: str) -> Number:
            """Convert a numeric string (int, decimal, or fraction) to Fraction or float."""
            try:
                exact_val = Fraction(raw)
            except (ValueError, ZeroDivisionError):
                raise InvalidFileFormatException(
                    f"Line {line_num}: Invalid {label} '{raw}' in {line}"
                )
    
            if self.exact:
                return exact_val
    
            try:
                float_val = float(exact_val)
            except OverflowError:
                raise InvalidFileFormatException(
                    f"Line {line_num}: Overflow in {label} '{raw}' in {line}"
                )
    
            if not math.isfinite(float_val):
                raise InvalidFileFormatException(
                    f"Line {line_num}: Non-finite {label} '{raw}' in {line}"
                )
            return float_val
    
    def _read_file(self, file_path=None) -> list[str]:
        path = Path(file_path) if file_path else self.file_path
        try:
            with open(path, "r", encoding="utf-8") as file:
                return file.readlines()
        except FileNotFoundError:
            raise FileNotFoundError(f'The path "{path}" doesn\'t exist')


if __name__ == "__main__":
    parser = EquationParser(r"data\input_equations.txt")

    equation, variables = parser.parse()
    print(equation)
    print(variables)