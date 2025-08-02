import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from cube import Cube
from solver import Solver

class TestCube(unittest.TestCase):

    def setUp(self):
        self.cube = Cube()

    def test_initial_state_solved(self):
        self.assertTrue(self.cube.is_solved())

    def test_move_U_and_U_prime(self):
        self.cube.move("U")
        self.assertFalse(self.cube.is_solved())
        self.cube.move("U'")
        self.assertTrue(self.cube.is_solved())

    def test_move_D_and_D_prime(self):
        self.cube.move("D")
        self.assertFalse(self.cube.is_solved())
        self.cube.move("D'")
        self.assertTrue(self.cube.is_solved())

    def test_move_F_and_F_prime(self):
        self.cube.move("F")
        self.assertFalse(self.cube.is_solved())
        self.cube.move("F'")
        self.assertTrue(self.cube.is_solved())

    def test_move_B_and_B_prime(self):
        self.cube.move("B")
        self.assertFalse(self.cube.is_solved())
        self.cube.move("B'")
        self.assertTrue(self.cube.is_solved())

    def test_move_L_and_L_prime(self):
        self.cube.move("L")
        self.assertFalse(self.cube.is_solved())
        self.cube.move("L'")
        self.assertTrue(self.cube.is_solved())

    def test_move_R_and_R_prime(self):
        self.cube.move("R")
        self.assertFalse(self.cube.is_solved())
        self.cube.move("R'")
        self.assertTrue(self.cube.is_solved())

class TestSolver(unittest.TestCase):

    def setUp(self):
        self.cube = Cube()
        self.solver = Solver(self.cube)

    def test_solver_on_solved_cube(self):
        solution = self.solver.solve()
        self.assertEqual(solution, [])

    def test_solver_not_implemented(self):
        self.cube.move("F")
        with self.assertRaises(NotImplementedError):
            self.solver.solve()

class TestIntegration(unittest.TestCase):

    def test_scramble_and_solve_flow(self):
        cube = Cube()
        scramble_moves = ["F", "R", "U'", "B", "L'", "D"]
        for move in scramble_moves:
            cube.move(move)
        self.assertFalse(cube.is_solved())
        solver = Solver(cube)
        with self.assertRaises(NotImplementedError):
            solver.solve()

if __name__ == "__main__":
    unittest.main()
