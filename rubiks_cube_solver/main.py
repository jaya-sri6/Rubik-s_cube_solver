from rubiks_cube_solver.cube import Cube
from rubiks_cube_solver.solver import Solver
from rubiks_cube_solver.utils.visualizer import Visualizer

def main():
    cube = Cube()
    visualizer = Visualizer(cube)

    print("Initial Cube State:")
    visualizer.display()

    # Example scramble moves
    scramble_moves = ["F", "R", "U'", "B", "L'", "D"]
    print("Scrambling cube with moves:", scramble_moves)
    for move in scramble_moves:
        cube.move(move)

    print("Scrambled Cube State:")
    visualizer.display()

    solver = Solver(cube)
    try:
        solution_moves = solver.solve()
        print("Solution moves:", solution_moves)
    except NotImplementedError as e:
        print(str(e))

if __name__ == "__main__":
    main()
