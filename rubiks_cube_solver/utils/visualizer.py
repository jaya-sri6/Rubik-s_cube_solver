import sys

class Visualizer:
    """
    A simple text-based visualizer for the NxN Rubik's Cube.
    Displays the cube faces in a readable format with colored output.
    """

    COLOR_MAP = {
        'W': '\033[97m',  # White
        'Y': '\033[93m',  # Yellow
        'G': '\033[92m',  # Green
        'B': '\033[94m',  # Blue
        'O': '\033[91m',  # Red (used for Orange for better visibility)
        'R': '\033[31m',  # Red
        'RESET': '\033[0m'
    }

    def __init__(self, cube):
        self.cube = cube
        self.use_color = sys.stdout.isatty()

    def colorize(self, text, color_code):
        if self.use_color:
            return f"{color_code}{text}{self.COLOR_MAP['RESET']}"
        else:
            return text

    def display(self):
        """
        Display the cube state in a human-readable format with colors.
        """
        faces = self.cube.faces
        size = self.cube.size

        def format_face(face):
            return [" ".join(self.colorize(sticker, self.COLOR_MAP.get(sticker, '')) for sticker in row) for row in faces[face]]

        # Print Up face
        print(" " * (size * 2), "Up")
        for row in format_face('U'):
            print(" " * (size * 2), row)

        # Print Left, Front, Right, Back faces side by side
        print("\nLeft Front Right Back")
        for i in range(size):
            left_row = " ".join(self.colorize(sticker, self.COLOR_MAP.get(sticker, '')) for sticker in faces['L'][i])
            front_row = " ".join(self.colorize(sticker, self.COLOR_MAP.get(sticker, '')) for sticker in faces['F'][i])
            right_row = " ".join(self.colorize(sticker, self.COLOR_MAP.get(sticker, '')) for sticker in faces['R'][i])
            back_row = " ".join(self.colorize(sticker, self.COLOR_MAP.get(sticker, '')) for sticker in faces['B'][i])
            print(f"{left_row}  {front_row}  {right_row}  {back_row}")

        # Print Down face
        print("\n", " " * (size * 2), "Down")
        for row in format_face('D'):
            print(" " * (size * 2), row)
