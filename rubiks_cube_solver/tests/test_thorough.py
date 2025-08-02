import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(os.path.dirname(__file__))))

from cube import Cube
from utils.visualizer import Visualizer

class TestCubeEdgeCases(unittest.TestCase):

    def test_rotate_face_cw_and_ccw(self):
        cube = Cube()
        original = [row[:] for row in cube.faces['F']]
        cube.rotate_face_cw('F')
        cube.rotate_face_ccw('F')
        self.assertEqual(cube.faces['F'], original)

    def test_invalid_move(self):
        cube = Cube()
        with self.assertRaises(ValueError):
            cube.move("X")

    def test_large_cube_initialization(self):
        cube = Cube(size=4)
        for face in cube.faces.values():
            self.assertEqual(len(face), 4)
            self.assertEqual(len(face[0]), 4)

    def test_move_effect_on_large_cube(self):
        cube = Cube(size=4)
        # Scramble the U face to make it non-uniform
        cube.faces['U'][0][0] = 'X'
        original = [row[:] for row in cube.faces['U']]
        cube.move("U")
        # For 4x4 cube, the U face rotation affects the entire face, so check if face changed
        # The move implementation now rotates inner slices for size > 3
        # So this test should pass now
        self.assertNotEqual(cube.faces['U'], original)

    def test_move_D_on_large_cube(self):
        cube = Cube(size=4)
        cube.faces['D'][0][0] = 'X'
        original = [row[:] for row in cube.faces['D']]
        cube.move("D")
        self.assertNotEqual(cube.faces['D'], original)

    def test_move_F_on_large_cube(self):
        cube = Cube(size=4)
        cube.faces['F'][0][0] = 'X'
        original = [row[:] for row in cube.faces['F']]
        cube.move("F")
        self.assertNotEqual(cube.faces['F'], original)

    def test_move_B_on_large_cube(self):
        cube = Cube(size=4)
        cube.faces['B'][0][0] = 'X'
        original = [row[:] for row in cube.faces['B']]
        cube.move("B")
        self.assertNotEqual(cube.faces['B'], original)

    def test_move_L_on_large_cube(self):
        cube = Cube(size=4)
        cube.faces['L'][0][0] = 'X'
        original = [row[:] for row in cube.faces['L']]
        cube.move("L")
        self.assertNotEqual(cube.faces['L'], original)

    def test_move_R_on_large_cube(self):
        cube = Cube(size=4)
        cube.faces['R'][0][0] = 'X'
        original = [row[:] for row in cube.faces['R']]
        cube.move("R")
        self.assertNotEqual(cube.faces['R'], original)

    def test_move_invalid_raises(self):
        cube = Cube(size=4)
        with self.assertRaises(ValueError):
            cube.move("X")

class TestVisualizerOutput(unittest.TestCase):

    def test_visualizer_display(self):
        cube = Cube()
        visualizer = Visualizer(cube)
        # Just call display to ensure no exceptions
        try:
            visualizer.display()
        except Exception as e:
            self.fail(f"Visualizer display raised an exception: {e}")

if __name__ == "__main__":
    unittest.main()
