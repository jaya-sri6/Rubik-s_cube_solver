# Rubik's Cube Solver

## Overview
This project provides a basic framework to represent and solve a standard 3x3 Rubik's Cube. It has been extended to support generalized NxN Rubik's Cubes, including inner slice rotations for cubes larger than 3x3.

## Project Structure
- `cube.py`: Contains the `Cube` class that models the cube's state and implements valid moves, now supporting NxN cubes with full move logic including inner slice rotations.
- `solver.py`: Contains the `Solver` class, a placeholder for the solving algorithm.
- `main.py`: Entry point to demonstrate scrambling and solving the cube.
- `README.md`: This file.
- `tests/`: Contains unit tests, including thorough tests for NxN cube moves and edge cases.

## How to Run
Run the main script to see the cube scrambled and an attempt to solve it:

### Using Python module run:
```
py -m rubiks_cube_solver.main
```

### Using the provided batch script (Windows):
Run `run_solver.bat` from the root project directory:
```
.\run_solver.bat
```

### Running Tests
Run all tests using unittest:
```
py -m unittest discover -s rubiks_cube_solver/tests
```

Run the thorough test suite specifically:
```
py -m unittest rubiks_cube_solver.tests.test_thorough
```

## Notes
- The cube representation supports all standard moves and has been extended to support NxN cubes with inner slice rotations.
- Thorough tests have been added for NxN moves, including previously skipped test cases for larger cubes.
- The solver currently is a placeholder and needs implementation of a solving algorithm.
- The project can be extended with more advanced solving techniques and UI visualization.
