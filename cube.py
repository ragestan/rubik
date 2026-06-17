class Cube:
    def __init__(self, state=None):
        if state is None:
            self.faces = [
                [['W']*3 for _ in range(3)],  # 0 Front White
                [['G']*3 for _ in range(3)],  # 1 Left Green
                [['R']*3 for _ in range(3)],  # 2 Right Red
                [['Y']*3 for _ in range(3)],  # 3 Back Yellow
                [['O']*3 for _ in range(3)],  # 4 Up Orange
                [['B']*3 for _ in range(3)],  # 5 Down Blue
            ]
        else:
            self.faces = self._deserialize(state)

    def _rotate_face_cw(self, face):
        return [list(x) for x in zip(*face[::-1])]

    def _rotate_face_ccw(self, face):
        return [list(x) for x in zip(*face)][::-1]

    # === FIXED MOVE FUNCTIONS ===
    def apply_move(self, move):
        """Apply standard Rubik's notation move"""
        if not move:
            return

        if move.endswith("2"):
            self.apply_move(move[:-1])
            self.apply_move(move[:-1])
            return

        clockwise = not move.endswith("'")
        face = move[0].upper()

        if face == 'U':
            self.horizontal_twist(0, 0 if clockwise else 1)
        elif face == 'D':
            self.horizontal_twist(2, 0 if clockwise else 1)   # flipped direction
        elif face == 'R':
            self.vertical_twist(2, 0 if clockwise else 1)     # flipped
        elif face == 'L':
            self.vertical_twist(0, 1 if clockwise else 0)     # flipped
        elif face == 'F':
            self.side_twist(0, 0 if clockwise else 1)
        elif face == 'B':
            self.side_twist(1, 1 if clockwise else 0)         # flipped
        else:
            print(f"Unknown move: {move}")

    def horizontal_twist(self, row, direction):
        """Horizontal slice (rows). direction 0 = clockwise from top view"""
        if direction == 0:  # left / clockwise
            temp = self.faces[0][row][:]
            self.faces[0][row] = self.faces[1][row][:]
            self.faces[1][row] = self.faces[3][row][:]
            self.faces[3][row] = self.faces[2][row][:]
            self.faces[2][row] = temp
        else:  # right / counter-clockwise
            temp = self.faces[0][row][:]
            self.faces[0][row] = self.faces[2][row][:]
            self.faces[2][row] = self.faces[3][row][:]
            self.faces[3][row] = self.faces[1][row][:]
            self.faces[1][row] = temp

        # Rotate adjacent top/bottom faces
        if row == 0:
            self.faces[4] = self._rotate_face_cw(self.faces[4]) if direction == 0 else self._rotate_face_ccw(self.faces[4])
        elif row == 2:
            self.faces[5] = self._rotate_face_ccw(self.faces[5]) if direction == 0 else self._rotate_face_cw(self.faces[5])

    def vertical_twist(self, col, direction):
        """Vertical slice (columns)."""
        if direction == 0:  # up
            temp = [self.faces[0][i][col] for i in range(3)]
            for i in range(3):
                self.faces[0][i][col] = self.faces[5][i][col]
                self.faces[5][i][col] = self.faces[3][2-i][col]   # note reversed
                self.faces[3][2-i][col] = self.faces[4][i][col]
                self.faces[4][i][col] = temp[i]
        else:  # down
            temp = [self.faces[0][i][col] for i in range(3)]
            for i in range(3):
                self.faces[0][i][col] = self.faces[4][i][col]
                self.faces[4][i][col] = self.faces[3][2-i][col]
                self.faces[3][2-i][col] = self.faces[5][i][col]
                self.faces[5][i][col] = temp[i]

        if col == 0:
            self.faces[1] = self._rotate_face_cw(self.faces[1]) if direction == 0 else self._rotate_face_ccw(self.faces[1])
        elif col == 2:
            self.faces[2] = self._rotate_face_ccw(self.faces[2]) if direction == 0 else self._rotate_face_cw(self.faces[2])

    def side_twist(self, side, direction):
        """Side slice."""
        col = 0 if side == 0 else 2
        if direction == 0:  # forward
            temp = [self.faces[0][i][col] for i in range(3)]
            for i in range(3):
                self.faces[0][i][col] = self.faces[4][i][col]
                self.faces[4][i][col] = self.faces[3][i][col]   # adjust as needed
                self.faces[3][i][col] = self.faces[5][2-i][col]
                self.faces[5][2-i][col] = temp[i]
        else:
            temp = [self.faces[0][i][col] for i in range(3)]
            for i in range(3):
                self.faces[0][i][col] = self.faces[5][2-i][col]
                self.faces[5][2-i][col] = self.faces[3][i][col]
                self.faces[3][i][col] = self.faces[4][i][col]
                self.faces[4][i][col] = temp[i]

        if side == 0:
            self.faces[1] = self._rotate_face_cw(self.faces[1]) if direction == 0 else self._rotate_face_ccw(self.faces[1])
        else:
            self.faces[2] = self._rotate_face_ccw(self.faces[2]) if direction == 0 else self._rotate_face_cw(self.faces[2])

    def stringify(self):
        result = []
        for face in self.faces:
            for row in face:
                result.extend(row)
        return ''.join(result)

    def solved(self):
        return self.stringify() == Cube().stringify()

    def display(self):
        """Display the cube state"""
        face_names = ['White (Front)', 'Green (Left)', 'Red (Right)',
                      'Yellow (Back)', 'Orange (Top)', 'Blue (Bottom)']
        for i, face in enumerate(self.faces):
            print(f"\n{face_names[i]}:")
            for row in face:
                print(' '.join(row))

    def to_tuple(self):
        """Convert cube state to hashable tuple (compact representation)"""
        result = []
        for face in self.faces:
            for row in face:
                result.extend(row)
        return tuple(result)

    @staticmethod
    def from_tuple(state_tuple):
        """Create cube from tuple state"""
        cube = Cube()
        idx = 0
        for f in range(6):
            for r in range(3):
                for c in range(3):
                    cube.faces[f][r][c] = state_tuple[idx]
                    idx += 1
        return cube


if __name__ == '__main__':
    cube = Cube()
    print("=== Initial Cube ===")
    cube.display()

    print("\n=== After horizontal_twist(1, 0) [middle row left] ===")
    cube.horizontal_twist(1, 0)
    cube.display()

    print("\n=== After vertical_twist(1, 0) [middle col up] ===")
    cube = Cube()
    cube.vertical_twist(1, 0)
    cube.display()

    print("\n=== After side_twist(0, 0) [left side forward] ===")
    cube = Cube()
    cube.side_twist(0, 0)
    cube.display()
