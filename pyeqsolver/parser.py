import re
import string
from collections import defaultdict
from .exceptions import * 

class EquationParser():
    def __init__(self, file_path):
        """Initialize the EquationParser with the path to the input file.

        Args:
            file_path (str): Path to the file containing the system of linear equations.
        """

        self.file_path = file_path

    def parse(self):
        """Parse the input file and convert its equations into an augmented matrix.

        Reads the contents of the input file, parses the equations, identifies the variables, and constructs the corresponding augmented matrix.

        Returns:
            tuple[list[list[float]], list[str]]:
                - matrix: The augmented coefficient matrix.
                - variables: A list of variable names in the order they appear.

        Raises:
            FileNotFoundError: If the specified input file does not exist.
            InvalidFileFormatException: If the file contains invalid equations
                or an unsupported format.
        """

        self.equations = self._read_file()
        matrix, variables = self._parse_lines()
        return matrix, variables

    def _parse_lines(self) -> tuple[list[list[float]], list[str]]:
        """Parse the equations read from the input file and construct an augmented matrix.

        Processes each equation by removing unnecessary whitespace, ignoring empty
        lines and comments, validating characters and syntax, and extracting
        variable coefficients and right-hand-side constants.

        Automatically identifies new variables and updates previously constructed
        rows to maintain consistent matrix dimensions. Combines coefficients
        when a variable appears multiple times in the same equation.

        Returns:
            tuple[list[list[float]], list[str]]:
                - matrix: The augmented coefficient matrix representing the system.
                - vars: A list of unique variable names in their order of appearance.

        Raises:
            InvalidFileFormatException: If an equation contains invalid characters,
                an incorrect number of equality signs, an empty side, consecutive
                operators, an invalid variable name, an invalid coefficient,
                an invalid right-hand side, or if the file contains no equations
                or variables.
        """

        variables = [] # To store variables characters
        results = [] # To temporarly store the RHS of the matrix 
        matrix = [] # The final matrix

        eq_num = 0 # To trach current equation
        for i, line in enumerate(self.equations, start=1):

            # Remove all spaces and \n  
            line = line.strip().replace(" ", "")

            # If empty line or comment skip it 
            if not len(line) or line[0] == '#':
                continue

            # Check for invalid characters
            valid_chars = set(string.ascii_letters + string.digits + "-+*=_.")
            valid_variables = set(string.ascii_letters + string.digits + "_")
            for char in line:
                if char not in valid_chars:
                    raise InvalidFileFormatException(f"Line {i}: Invalid character '{char}' in {line}")

            # Split RHS and LHS
            split_line = line.split('=')

            if len(split_line) != 2:
                raise InvalidFileFormatException(f"Line {i}: no or more than one '=' in {line}")
            left, right = split_line    


            # Split LHS by operators
            left = re.split(r'(\+|\-)', left)
            # Neglect empty strings
            left = [s for s in left if s]
            if len(left) == 0:
                raise InvalidFileFormatException(f"Line {i}: Empty LHS in {line}")

            coef_var = defaultdict(float) # # Create a map of variables | Var: Coeff
            matrix.append([0]*len(variables)) # Add a new line for this equation
            negative = False # Negative flag
            last_operator = False # To check for consecitive operators
            j = 0

            # Iterate through LHS
            for segment in left:
                # If first character in line is "-" raise a flag
                if segment in ['+', '-']:
                    if last_operator: # If two consecitive operators, raise error
                        raise InvalidFileFormatException(f"Line {i}: Can't have multiple operators in a row in {line}")
                    last_operator = True
                    negative = segment == '-'
                    continue
                
                j = 0
                last_operator = False

                # Read the coefficient of the variable
                coeff_str = ''
                while j < len(segment) and (segment[j].isdigit() or segment[j] == '.'):
                    coeff_str += segment[j]
                    j += 1
                if j == len(segment):
                    raise InvalidFileFormatException(f"Line {i}: Variable missing in term {segment} in {line}")
                    
                # Convert to float, make it 1 if no coefficient detected
                try:
                    coeff = float(coeff_str) if coeff_str else 1.0
                    # Negate the coefficient of negative flag is raised
                    coeff = -coeff if negative else coeff
                except:
                    raise InvalidFileFormatException(f"Line {i}: Invalid coefficient {coeff_str} in {line}")
                

                # Allow '*' only after an explicit coefficient
                if segment[j] == "*":
                    if not coeff_str:
                        raise InvalidFileFormatException(f"Line {i}: Missing coefficient before '*' in {line}")
                    j += 1
                    if j == len(segment):
                        raise InvalidFileFormatException(f"Line {i}: Missing variable after '*' in {line}")
                
                # Save the variable as the rest of the segment
                variable = segment[j:]
                # Check the if variable starts with number or contains invalid characters
                if variable[0].isnumeric() or any(c not in valid_variables for c in variable):
                    raise InvalidFileFormatException(f"Line {i}: Invalid variable name {variable} in {line}")

                
                # If new variable, add it and increase all equation sizes
                if variable not in variables:
                    variables.append(variable)
                    for eq in matrix:
                        eq.append(0)

                # Update the map
                coef_var[variable] += coeff

            # Raise error if last segment was an operator
            if last_operator:
                raise InvalidFileFormatException(f"Line {i}: Trailing operator on LHS in {line}")
            

            # Add coefficient to matrix:
            for var in variables:
                matrix[eq_num][variables.index(var)] = coef_var[var]

            # Save the RHS if correct
            try:
                results.append(float(right)) # Append the RHS value
            except ValueError:
                if len(right) == 0:
                    msg = f"Line {i}: Empty RHS in {line}"
                else:
                    msg = f"Line {i}: Invalid RHS '{right}' in {line}"
                raise InvalidFileFormatException(msg)
            
            eq_num += 1

        for i, eq in enumerate(matrix):
            eq.append(results[i])

        # Check for empteness
        if len(matrix) == 0 or len(variables) == 0:
            raise InvalidFileFormatException(f"An empty file, or only comments")
        return matrix, variables

    def _read_file(self, file_path=None):
        """Read the equations from the specified input file.

        Args:
            file_path (str, optional): Path to the file to read. If omitted, the path provided during initialization is used.

        Returns:
            list[str]: A list containing the lines read from the file.

        Raises:
            FileNotFoundError: If the specified file does not exist.
        """

        file_path = file_path if file_path else self.file_path
        # Read the file
        try:
            with open(file_path, 'r') as file:
                return file.readlines()
        except FileNotFoundError: # File not found
            raise FileNotFoundError(f'The path "{file_path}" doesn\'t exist')


if __name__ == "__main__":
    parser = EquationParser(r"data\input_equations.txt")

    equation, variables = parser.parse()
    print(equation)
    print(variables)