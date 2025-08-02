class Cube:
    """
    Represents a generalized NxN Rubik's Cube.
    The cube state is represented by 6 faces, each with NxN stickers.
    Faces: U (Up), D (Down), F (Front), B (Back), L (Left), R (Right)
    """

    def __init__(self, size=3):
        if size < 1:
            raise ValueError("Cube size must be at least 1")
        self.size = size
        # Initialize a solved cube with each face having a uniform color
        self.faces = {
            'U': [[ 'W' for _ in range(size)] for _ in range(size)],
            'D': [[ 'Y' for _ in range(size)] for _ in range(size)],
            'F': [[ 'G' for _ in range(size)] for _ in range(size)],
            'B': [[ 'B' for _ in range(size)] for _ in range(size)],
            'L': [[ 'O' for _ in range(size)] for _ in range(size)],
            'R': [[ 'R' for _ in range(size)] for _ in range(size)],
        }

    def rotate_face_cw(self, face):
        """Rotate a face clockwise."""
        old_face = self.faces[face]
        size = self.size
        new_face = [[None]*size for _ in range(size)]
        for i in range(size):
            for j in range(size):
                new_face[j][size - 1 - i] = old_face[i][j]
        self.faces[face] = new_face

    def rotate_face_ccw(self, face):
        """Rotate a face counter-clockwise."""
        old_face = self.faces[face]
        size = self.size
        new_face = [[None]*size for _ in range(size)]
        for i in range(size):
            for j in range(size):
                new_face[size - 1 - j][i] = old_face[i][j]
        self.faces[face] = new_face

    def _get_col(self, face, col_idx):
        """Get a column from a face as a list."""
        return [self.faces[face][i][col_idx] for i in range(self.size)]

    def _set_col(self, face, col_idx, col_values):
        """Set a column on a face from a list."""
        for i in range(self.size):
            self.faces[face][i][col_idx] = col_values[i]

    def _get_row(self, face, row_idx):
        """Get a row from a face as a list."""
        return self.faces[face][row_idx][:]

    def _set_row(self, face, row_idx, row_values):
        """Set a row on a face from a list."""
        self.faces[face][row_idx] = row_values[:]

    def move(self, move):
        """
        Perform a move on the cube.
        Moves: U, U', D, D', F, F', B, B', L, L', R, R'
        """
        if move not in ["U", "U'", "D", "D'", "F", "F'", "B", "B'", "L", "L'", "R", "R'"]:
            raise ValueError(f"Invalid move: {move}")

        if move == "U":
            self._move_U()
        elif move == "U'":
            self._move_U(prime=True)
        elif move == "D":
            self._move_D()
        elif move == "D'":
            self._move_D(prime=True)
        elif move == "F":
            self._move_F()
        elif move == "F'":
            self._move_F(prime=True)
        elif move == "B":
            self._move_B()
        elif move == "B'":
            self._move_B(prime=True)
        elif move == "L":
            self._move_L()
        elif move == "L'":
            self._move_L(prime=True)
        elif move == "R":
            self._move_R()
        elif move == "R'":
            self._move_R(prime=True)

    def _move_U(self, prime=False):
        s = self.size
        print("Before U move, U face:")
        for row in self.faces['U']:
            print(row)
        if prime:
            temp = self._get_row('F', 0)
            self._set_row('F', 0, self._get_row('R', 0))
            self._set_row('R', 0, self._get_row('B', 0))
            self._set_row('B', 0, self._get_row('L', 0))
            self._set_row('L', 0, temp)
            self.rotate_face_ccw('U')
        else:
            temp = self._get_row('F', 0)
            self._set_row('F', 0, self._get_row('L', 0))
            self._set_row('L', 0, self._get_row('B', 0))
            self._set_row('B', 0, self._get_row('R', 0))
            self._set_row('R', 0, temp)
            self.rotate_face_cw('U')
        print("After U move, U face:")
        for row in self.faces['U']:
            print(row)

        # For NxN cubes larger than 3, rotate inner slices of U layer
        if s > 3:
            for layer in range(1, s-1):
                if prime:
                    temp = self._get_row('F', layer)
                    self._set_row('F', layer, self._get_row('R', layer))
                    self._set_row('R', layer, self._get_row('B', layer))
                    self._set_row('B', layer, self._get_row('L', layer))
                    self._set_row('L', layer, temp)
                else:
                    temp = self._get_row('F', layer)
                    self._set_row('F', layer, self._get_row('L', layer))
                    self._set_row('L', layer, self._get_row('B', layer))
                    self._set_row('B', layer, self._get_row('R', layer))
                    self._set_row('R', layer, temp)

    def _move_D(self, prime=False):
        s = self.size
        if prime:
            temp = self._get_row('F', s-1)
            self._set_row('F', s-1, self._get_row('L', s-1))
            self._set_row('L', s-1, self._get_row('B', s-1))
            self._set_row('B', s-1, self._get_row('R', s-1))
            self._set_row('R', s-1, temp)
            self.rotate_face_ccw('D')
        else:
            temp = self._get_row('F', s-1)
            self._set_row('F', s-1, self._get_row('R', s-1))
            self._set_row('R', s-1, self._get_row('B', s-1))
            self._set_row('B', s-1, self._get_row('L', s-1))
            self._set_row('L', s-1, temp)
            self.rotate_face_cw('D')

        # For NxN cubes larger than 3, rotate inner slices of D layer
        if s > 3:
            for layer in range(1, s//2):
                if prime:
                    temp = self._get_row('F', s-1-layer)
                    self._set_row('F', s-1-layer, self._get_row('R', s-1-layer))
                    self._set_row('R', s-1-layer, self._get_row('B', s-1-layer))
                    self._set_row('B', s-1-layer, self._get_row('L', s-1-layer))
                    self._set_row('L', s-1-layer, temp)
                else:
                    temp = self._get_row('F', s-1-layer)
                    self._set_row('F', s-1-layer, self._get_row('L', s-1-layer))
                    self._set_row('L', s-1-layer, self._get_row('B', s-1-layer))
                    self._set_row('B', s-1-layer, self._get_row('R', s-1-layer))
                    self._set_row('R', s-1-layer, temp)

    def _move_F(self, prime=False):
        s = self.size
        if prime:
            temp = self._get_row('U', s-1)
            self._set_row('U', s-1, list(reversed(self._get_col('R', 0))))
            self._set_col('R', 0, self._get_row('D', 0))
            self._set_row('D', 0, list(reversed(self._get_col('L', s-1))))
            self._set_col('L', s-1, temp)
            self.rotate_face_ccw('F')

            # Inner slices for NxN > 3
            if s > 3:
                for layer in range(1, s-1):
                    temp = self._get_col('U', s-1-layer)
                    self._set_col('U', s-1-layer, self._get_row('R', layer))
                    self._set_row('R', layer, list(reversed(self._get_col('D', layer))))
                    self._set_col('D', layer, self._get_row('L', s-1-layer))
                    self._set_row('L', s-1-layer, list(reversed(temp)))
        else:
            temp = self._get_row('U', s-1)
            self._set_row('U', s-1, self._get_col('L', s-1))
            self._set_col('L', s-1, list(reversed(self._get_row('D', 0))))
            self._set_row('D', 0, self._get_col('R', 0))
            self._set_col('R', 0, list(reversed(temp)))
            self.rotate_face_cw('F')

            # Inner slices for NxN > 3
            if s > 3:
                for layer in range(1, s-1):
                    temp = self._get_col('U', s-1-layer)
                    self._set_col('U', s-1-layer, list(reversed(self._get_row('L', layer))))
                    self._set_row('L', layer, self._get_col('D', layer))
                    self._set_col('D', layer, list(reversed(self._get_row('R', s-1-layer))))
                    self._set_row('R', s-1-layer, temp)

    def _move_B(self, prime=False):
        s = self.size
        if prime:
            temp = self._get_row('U', 0)
            self._set_row('U', 0, self._get_col('L', 0))
            self._set_col('L', 0, list(reversed(self._get_row('D', s-1))))
            self._set_row('D', s-1, self._get_col('R', s-1))
            self._set_col('R', s-1, list(reversed(temp)))
            self.rotate_face_ccw('B')

            # Inner slices for NxN > 3
            if s > 3:
                for layer in range(1, s-1):
                    temp = self._get_col('U', layer)
                    self._set_col('U', layer, self._get_row('L', layer))
                    self._set_row('L', layer, list(reversed(self._get_col('D', s-1-layer))))
                    self._set_col('D', s-1-layer, self._get_row('R', s-1-layer))
                    self._set_row('R', s-1-layer, list(reversed(temp)))
        else:
            temp = self._get_row('U', 0)
            self._set_row('U', 0, list(reversed(self._get_col('R', s-1))))
            self._set_col('R', s-1, self._get_row('D', s-1))
            self._set_row('D', s-1, list(reversed(self._get_col('L', 0))))
            self._set_col('L', 0, temp)
            self.rotate_face_cw('B')

            # Inner slices for NxN > 3
            if s > 3:
                for layer in range(1, s-1):
                    temp = self._get_col('U', layer)
                    self._set_col('U', layer, list(reversed(self._get_row('R', layer))))
                    self._set_row('R', layer, self._get_col('D', s-1-layer))
                    self._set_col('D', s-1-layer, list(reversed(self._get_row('L', s-1-layer))))
                    self._set_row('L', s-1-layer, temp)

    def _move_L(self, prime=False):
        s = self.size
        if prime:
            temp = self._get_col('U', 0)
            self._set_col('U', 0, self._get_col('F', 0))
            self._set_col('F', 0, self._get_col('D', 0))
            self._set_col('D', 0, list(reversed(self._get_col('B', s-1))))
            self._set_col('B', s-1, list(reversed(temp)))
            self.rotate_face_ccw('L')

            # Inner slices for NxN > 3
            if s > 3:
                for layer in range(1, s-1):
                    temp = self._get_col('U', layer)
                    self._set_col('U', layer, self._get_col('F', layer))
                    self._set_col('F', layer, self._get_col('D', layer))
                    self._set_col('D', layer, list(reversed(self._get_col('B', s-1-layer))))
                    self._set_col('B', s-1-layer, list(reversed(temp)))
        else:
            temp = self._get_col('U', 0)
            self._set_col('U', 0, list(reversed(self._get_col('B', s-1))))
            self._set_col('B', s-1, list(reversed(self._get_col('D', 0))))
            self._set_col('D', 0, self._get_col('F', 0))
            self._set_col('F', 0, temp)
            self.rotate_face_cw('L')

            # Inner slices for NxN > 3
            if s > 3:
                for layer in range(1, s-1):
                    temp = self._get_col('U', layer)
                    self._set_col('U', layer, list(reversed(self._get_col('B', s-1-layer))))
                    self._set_col('B', s-1-layer, list(reversed(self._get_col('D', layer))))
                    self._set_col('D', layer, self._get_col('F', layer))
                    self._set_col('F', layer, temp)

    def _move_R(self, prime=False):
        s = self.size
        if prime:
            temp = self._get_col('U', s-1)
            self._set_col('U', s-1, list(reversed(self._get_col('B', 0))))
            self._set_col('B', 0, list(reversed(self._get_col('D', s-1))))
            self._set_col('D', s-1, self._get_col('F', s-1))
            self._set_col('F', s-1, temp)
            self.rotate_face_ccw('R')

            # Inner slices for NxN > 3
            if s > 3:
                for layer in range(1, s-1):
                    temp = self._get_col('U', s-1-layer)
                    self._set_col('U', s-1-layer, list(reversed(self._get_col('B', layer))))
                    self._set_col('B', layer, list(reversed(self._get_col('D', s-1-layer))))
                    self._set_col('D', s-1-layer, self._get_col('F', s-1-layer))
                    self._set_col('F', s-1-layer, temp)
        else:
            temp = self._get_col('U', s-1)
            self._set_col('U', s-1, self._get_col('F', s-1))
            self._set_col('F', s-1, self._get_col('D', s-1))
            self._set_col('D', s-1, list(reversed(self._get_col('B', 0))))
            self._set_col('B', 0, list(reversed(temp)))
            self.rotate_face_cw('R')

            # Inner slices for NxN > 3
            if s > 3:
                for layer in range(1, s-1):
                    temp = self._get_col('U', s-1-layer)
                    self._set_col('U', s-1-layer, self._get_col('F', s-1-layer))
                    self._set_col('F', s-1-layer, self._get_col('D', s-1-layer))
                    self._set_col('D', s-1-layer, list(reversed(self._get_col('B', layer))))
                    self._set_col('B', layer, list(reversed(temp)))

    def is_solved(self):
        """Check if the cube is solved."""
        for face in self.faces:
            color = self.faces[face][0][0]
            for row in self.faces[face]:
                for sticker in row:
                    if sticker != color:
                        return False
        return True

    def __str__(self):
        """Return a string representation of the cube."""
        result = ""
        for face in ['U', 'D', 'F', 'B', 'L', 'R']:
            result += f"{face} face:\n"
            for row in self.faces[face]:
                result += " ".join(row) + "\n"
            result += "\n"
        return result
