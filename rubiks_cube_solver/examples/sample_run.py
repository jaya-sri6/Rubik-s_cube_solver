import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(os.path.dirname(__file__))))

from cube import Cube
from solver import Solver
from utils.visualizer import Visualizer

def main():
    # Create a 3x3 cube
    cube = Cube(size=3)
    visualizer = Visualizer(cube)

    print("Initial Cube State:")
    visualizer.display()

    # Scramble moves
    scramble_moves = ["F", "R", "U'", "B", "L'", "D"]
    print("Scrambling cube with moves:", scramble_moves)
    for move in scramble_moves:
        cube.move(move)

    print("Scrambled Cube State:")
    visualizer.display()

    # Solve (placeholder)
    solver = Solver(cube)
    try:
        solution_moves = solver.solve()
        print("Solution moves:", solution_moves)
    except NotImplementedError:
        print("Solver not implemented yet.")

if __name__ == "__main__":
    main()
