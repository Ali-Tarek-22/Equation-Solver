import unittest
# from ..pyeqsolver.solver import * # Only works if you run the script as a module from outside the folder

import sys
import os

# print(f"Python module search path: {sys.path[0]}")

# pyeqsolver absolute path 
target_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../pyeqsolver"))

# Add it to sys.path before importing
sys.path.insert(0, target_dir)

from pyeqsolver.parser import EquationParser
from pyeqsolver.exceptions import *




class TestSolver(unittest.TestCase):
    @classmethod
    def setUpClass(cls): # Run once at the beginning
        #  return super().setUpClass()(cls):
        pass

    @classmethod
    def tearDownClass(cls): # Run once at the end
        #  return super().tearDownClass()
        pass

    def setUp(self): # Run before each test
        #  return super().setUp()
        pass
    def tearDown(self): # Run after each test
        # return super().tearDown()
        pass

    
    def test_parser_1(self): # Must start with test
        matrix = [
            [10.0, 5.0, 0.0, 5.0],
            [0.0, 4.0, 3.0, 10.0],
            [1.0, 0.0, 6.0, 12.0],
        ]
        variables = ['x1', 'x2', 'x3']
        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["10x1 + 5x2 = 5 \n", "4x2 + 3x3 = 10 \n", "x1 + 6x3 = 12"]
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_2(self): 
        matrix = [
            [1.0, 1.0, 1.0, 6.0],
            [0.0, 2.0, 5.0, -4.0],
            [2.0, 5.0, -1.0, 27.0],
        ]
        variables = ['x', 'y', 'z']
        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["x + y + z = 6","2*y + 5z = -4","2x + 5y - z = 27"]
    
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_3(self): 
        matrix = [
            [1.0, 1.0, 1.0, 1.0, 10.0],
            [2.0, 3.0, -1.0, 4.0, 21.0],
            [3.0, -1.0, 2.0, -1.0, 3.0],
            [4.0, 2.0, -3.0, 1.0, 3.0],
        ]
        variables = ['x', 'y', 'z', 'w']
        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["x + y + z+w=10   ","2x + 3 * y-z + 4w = 21","-1w - y + 2z + 3 * x = 3", "4x+2y-3*z+1w=3"]
    
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_4(self): 
        matrix = [
            [3.0, 2.0, 5.0],
            [6.0, 4.0, 8.0],
        ]
        variables = ['x', 'y']
        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["3x + 2y = 5","6x + 4y = 8"]
    
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_5(self): 
        matrix = [
            [0.00000001, 1.0, 1.0],
            [1.0, 1.0, 2.0]
        ]
        variables = ['x', 'y']
        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["0.00000001x + 1y = 1","1*x + y = 2"]
    
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_6(self): 
        matrix = [
            [1.0, 1.0, 1.0, 6.0],
            [1.0, 1.0, 2.0, 9.0],
            [1.0, 2.0, 1.0, 8.0]
        ]
        variables = ['x', 'y', 'z']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["x + y + z = 6","x + y + 2z = 9","x + 2y + z = 8"]
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_7(self): 
        matrix = [
            [1.0, 1.0, -1.0, 10.0],
            [0.0, 1.0, 0.0, 15.0],
            [1.0, -1.0, 1.0, 5.0]
        ]
        variables = ['x', 'y', 'z']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["x + y - z = 10","y - z + z = 15","z + x - y = 5"]
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_8(self): 
        matrix = [
            [0.5, 1.5, 3.5],
            [2.0, -1.0, 0.0],
        ]
        variables = ['a', 'b']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = [".5a + 1.5b = 3.5","2a - b = 0"]
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_9(self): 
        matrix = [
            [3.0, 1.0],
        ]
        variables = ['x']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["3x = 1"]
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_10(self): 
        matrix = [
            [1.0, 1.0, 3.0],
            [1.0, -1.0, 1.0],
            [2.0, 2.0, 6.0],
        ]
        variables = ['x', 'y']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["x + y = 3", "x - y = 1", "2x + 2y = 6"]
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_11(self): 
        matrix = [
            [1.0, 1.0, 2.0],
            [1.0, 1.0, 3.0],
        ]
        variables = ['x', 'y']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["x + y = 2", "x + y = 3"]
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_12(self): 
        matrix = [
            [1.0, 1.0, 2.0],
            [2.0, 2.0, 4.0],
        ]
        variables = ['x', 'y']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["x + y = 2", "2x + 2y = 4"]
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_13(self): 
        matrix = [
            [1.0, 1.0, 1.0, 2.0],
            [1.0, -1.0, 0.0, 0.0],
        ]
        variables = ['x', 'y', 'z']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["x + y + z = 2", "x - y = 0"]
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)


    def test_parser_14(self): 
        matrix = [
            [2.0, 3.0, 7.0],
        ]
        variables = ['x', 'y']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["2x + 3 * y =7"]
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_15(self): 
        matrix = [
            [3.0, 2.0, 10.0, 5.0],
            [6.0, 4.0, -1.0, 10.0],
        ]
        variables = ['x', 'y', 'z']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["3x + 2y + 10z= 5", "6x + 4y - z= 10"]
    
        equations, vars = parser._parse_lines()

        self.assertEqual(matrix, equations)
        self.assertEqual(variables, vars)

    
    def test_parser_16(self): 
        matrix = [
            [2.0, 3.0, 7.0],
        ]
        variables = ['x', 'y']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["2x + (3y) = 7"]
        
        self.assertRaises(InvalidFileFormatException, parser._parse_lines)

    
    def test_parser_17(self): 
        matrix = [
            [2.0, 3.0, 7.0],
        ]
        variables = ['x', 'y']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["2x + 3y 7"]
        
        self.assertRaises(InvalidFileFormatException, parser._parse_lines)


    def test_parser_18(self): 
        matrix = [
            [2.0, 3.0, 7.0],
        ]
        variables = ['x', 'y']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = ["2x + 3y == 7"]
        
        self.assertRaises(InvalidFileFormatException, parser._parse_lines)


    def test_parser_19(self): 
        matrix = [
            [2.0, 3.0, 7.0],
        ]
        variables = ['x', 'y']

        parser = EquationParser(file_path="data/input_equations.txt")
        parser.equations = [""]

        self.assertRaises(InvalidFileFormatException, parser._parse_lines)

    def test_parser_20(self): 
        matrix = [
            [2.0, 3.0, 7.0],
        ]
        variables = ['x', 'y']

        parser = EquationParser(file_path="data/ilnput_equations.txt")
        parser.equations = [""]
        
        self.assertRaises(FileNotFoundError, parser.parse)

# # To be able to run the script directly:
if __name__ == "__main__":
    unittest.main()