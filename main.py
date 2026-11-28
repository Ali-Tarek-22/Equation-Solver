from pyeqsolver import *
import argparse

def non_negative_int(value: str) -> int:
    n = int(value)
    if n < 0:
        raise argparse.ArgumentTypeError("precision must be 0 or greater")
    return n

arg_parser = argparse.ArgumentParser()
arg_parser.add_argument("-i", "--input", default="data/input_equations.txt")
arg_parser.add_argument("-o", "--output", default="data/solution.json")

mode_group = arg_parser.add_mutually_exclusive_group()
mode_group.add_argument("--exact", action="store_true")
mode_group.add_argument("-p", "--precision", type=non_negative_int, default=None,
                        help="Number of decimal places for float solutions.")

args = arg_parser.parse_args()

exporter = JSONExporter(output_path=args.output, precision=args.precision)

try:
    # 1. Parse equations from the file
    parser = EquationParser(file_path=args.input, exact=args.exact)
    matrix, variables = parser.parse()

    # 2. Solve with Gaussian Elimination
    solver = GaussianSolver(matrix=matrix, variables=variables, exact=args.exact)
    solutions = solver.solve()   # {'x1': 0.0, 'x2': 1.0, 'x3': 2.0}

    # 3. Export the result
    exporter.save(solutions=solutions, metadata=solver.get_metadata())
    print("Solved. Results written to data/solution.json")

except (PyEqSolverError, FileNotFoundError) as e:
    exporter.save_error(e)
    print(f"Could not solve the system: {e}")