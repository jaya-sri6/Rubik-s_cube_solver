def test_rotate_face():
    import numpy as np
    face = np.array([
        ['W', 'W', 'W', 'W'],
        ['W', 'W', 'W', 'W'],
        ['W', 'W', 'W', 'W'],
        ['W', 'W', 'W', 'W']
    ])

    def rotate_face_cw(face):
        return np.rot90(face, -1)

    def rotate_face_ccw(face):
        return np.rot90(face, 1)

    print("Original face:")
    for row in face.tolist():
        print(row)

    face_cw = rotate_face_cw(face)
    print("Face after clockwise rotation:")
    for row in face_cw.tolist():
        print(row)

    face_ccw = rotate_face_ccw(face)
    print("Face after counter-clockwise rotation:")
    for row in face_ccw.tolist():
        print(row)

if __name__ == "__main__":
    test_rotate_face()
