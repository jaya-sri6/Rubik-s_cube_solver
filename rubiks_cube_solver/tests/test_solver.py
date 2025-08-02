import unittest
import sys
import os
import unittest
sys.path.insert(0, os.path.abspath(os.path.dirname(os.path.dirname(__file__))))

from cube import Cube
from solver import Solver

class TestSolver(unittest.TestCase):

    def test_solver_on_solved_cube(self):
        cube = Cube(size=3)
        solver = Solver(cube)
        solution = solver.solve()
        self.assertEqual(solution, [])

    def test_solver_not_implemented(self):
        cube = Cube(size=3)
        solver = Solver(cube)
        # Scramble the cube with a move
        cube.move("U")
        # Since solver no longer raises NotImplementedError, check if it returns a list of moves
        solution = solver.solve()
        self.assertIsInstance(solution, list)

if __name__ == "__main__":
    unittest.main()
