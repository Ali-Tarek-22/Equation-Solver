from .exceptions import *
from fractions import Fraction

Number = float | Fraction

class GaussianSolver():

    def __init__(self, matrix, variables, exact: bool = False):
            """Initialize the GaussianSolver with an augmented matrix and variable names.
            
                Args:
                    matrix (list[list[float]]): The augmented coefficient matrix representing the system of linear equations.
                    variables (str, optional): The names of the variables in the system.
            
                Initializes the matrix dimensions, numerical tolerance, and solutions dictionary.
            """
            self.exact = exact
            self.variables = variables
            if self.exact:
                # Cnvert to Fraction if not already Fraction
                self.matrix = [[v if isinstance(v, Fraction) else Fraction(str(v)) for v in row] for row in matrix]
            else:
                self.matrix = [[float(v) for v in row] for row in matrix]
            self.rows = len(self.matrix)
            self.columns = len(self.matrix[0]) if self.rows else 0
            self.num_variables = len(self.variables)
            self.__ABSOLUTE = 1e-9
            self.solutions = {}

    def solve(self) -> dict[str, float]:
        """Solve the system of linear equations using Gaussian elimination.

        Checks the matrix for consistency and dimensional validity, transforms it into Reduced Row Echelon Form (RREF), and extracts the solution.

        Returns:
            dict[str, float]: A dictionary mapping each variable to its solution.

        Raises:
            DimensionMismatchException: If the number of equations is less than the number of variables.
            InconsistentSystemException: If the system has no solution.
            InfiniteSolutionsException: If the system has infinitely many solutions.
        """

        # Check matrix before RREF
        self._check_matrix()
        # Callculate the RREF of the matrix
        self._rref()
        # Check if the system is solvable
        self._check_matrix()
        
        self._find_solution()

        return self.solutions


    def get_metadata(self) -> dict:
        """Retrieve metadata about the system of linear equations.

        Returns:
            dict: A dictionary containing:
                - num_variables (int): The number of variables.
                - num_equations (int): The number of equations.
        """
        metadata = {"num_variables": self.num_variables,"num_equations": self.rows}
        if self.exact:
            metadata["exact"] = self.exact

        return metadata

    def _rref(self):
        """Transform the augmented matrix into Reduced Row Echelon Form (RREF).

        Modifies:
            self.matrix: The matrix is transformed in place into RREF.
        """

        # Iterate through each column
        current_row = 0
        for current_col in range(self.columns-1):
            # Get maximum absolute pivot in the column (at first assume maximum pivot is the curront one)
            max_pivot = self.matrix[current_row][current_col]
            max_pivot_idx = current_row
            for row in range(current_row, self.rows):
                if abs(self.matrix[row][current_col] )> abs(max_pivot):
                    max_pivot = self.matrix[row][current_col]
                    max_pivot_idx = row

            # If zero column, skip it
            if self._is_zero(max_pivot): 
                continue
            pivot_row = max_pivot_idx

            # Swap rows (if found larger pivot)
            if pivot_row != current_row:
                self.matrix[pivot_row], self.matrix[current_row] = self.matrix[current_row], self.matrix[pivot_row]
            # Update the pivot 

            # Normalize the row
            pivot = self.matrix[current_row][current_col]
            for col in range(self.columns):
                self.matrix[current_row][col] = self._zeroize(self.matrix[current_row][col]/pivot)

            # Eliminate numbers above and below
            for row in range(self.rows):
                # Don't subtract the row from itself
                coeff = self.matrix[row][current_col]
                if row == current_row or self._is_zero(coeff):
                    continue
                for col in range(self.columns):
                    self.matrix[row][col] = self._zeroize(self.matrix[row][col]-self.matrix[current_row][col] * coeff)
            current_row += 1

    def _check_matrix(self):
        """Check the matrix for dimensional validity and system consistency.

        Determines the rank of the coefficient matrix and checks whether the system has a unique solution.

        Raises:
            DimensionMismatchException: If there are fewer equations than variables.
            InconsistentSystemException: If a row represents an impossible equation (0 = nonzero).
            InfiniteSolutionsException: If the rank is less than the number of variables.
        """

        if self.rows < len(self.variables):
            # Create the message
            variables_str = ", ".join(self.variables)
            raise DimensionMismatchException(f"{self.rows} equations for {self.num_variables} variables ({variables_str})")

        num_zero_rows = 0
        for i in range(self.rows):
            # If the row is not 0s, skip it
            if not self._is_zero_row(self.matrix[i][:-1]):
                    continue
            # A row whose coefficients are all zero but whose constant is not
            if not self._is_zero(self.matrix[i][-1]):
                raise InconsistentSystemException(f"The system has no solution (row reduces to 0 = {self.matrix[i][-1]})")
            # A row and its constant are zero 
            else:
                num_zero_rows += 1
        rank = self.rows - num_zero_rows
        if  rank < self.num_variables:
            raise InfiniteSolutionsException(f"Infinitely many solutions: rank {rank} < {self.num_variables} variables")


    def _find_solution(self):
        """Extract the values of the variables from the RREF matrix.

        Iterates through the nonzero rows, identifies their leading coefficients, and stores the corresponding variable values in self.solutions.

        Modifies:
            self.solutions: Fills the dictionary with variable names as keys and their corresponding solution values.
        """

        for i in range(self.rows):
            # If zero row, skip it
            if self._is_zero_row(self.matrix[i][:-1]):
                continue

            j = 0
            while j < self.columns and self._is_zero(self.matrix[i][j]):
                j += 1

            self.solutions[self.variables[j]] = self.matrix[i][-1] 

    def _is_zero(self, num: Number) -> bool:
        """Determine whether a row contains only zeros.

        Returns:
            bool: True if the number is zero, else False.
        """
        return num == 0 if self.exact else abs(num) <= self.__ABSOLUTE

    def _is_zero_row(self, row):
        """Determine whether a row contains only zeros.

        Args:
            row (list[float]): The row to examine.

        Returns:
            bool: True if every element is zero, False otherwise.
        """

        return all(self._is_zero(val) for val in row)

            
    def _zeroize(self, num):
        """Eliminate floating-point precision errors by treating small values as zero.

        Args:
            num (float): The number to check.

        Returns:
            float: Zero if the absolute value of num is less than or equal to the defined tolerance; otherwise, returns num unchanged.
        """

        if self.exact:
            return num
        # return num if abs(num) > self.__ABSOLUTE else 0
        return num if abs(num) > self.__ABSOLUTE else 0.0


    def __str__(self):
        """Return a string representation of the augmented coefficient matrix.

        Returns:
            str: A formatted representation of the matrix, with each row displayed on a separate line.
        """

        result = "Equations matrix:\n["
        for row in self.matrix:
            result += str(row) + ",\n"
        result = result[:-1] + "]"
        return result

if __name__ == '__main__':
    matrix = [
        [1, 4, 3, -1, 5],
        [1, -1, 1, 2, 6],
        [4, 1, 6, 5, 9],
        [-1, 1, 5, -1, 2],

    ]
    variables = ['v1', 'v2', 'v3', 'v4']
    solver = GaussianSolver(matrix, variables)
    try:
        solution = solver.solve()
        print(solution)
    except PyEqSolverError as e:
        print(type(e).__name__, e)
        print(solver)
