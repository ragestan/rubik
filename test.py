from cube import Cube

cube = Cube()
print("Initial:")
cube.display()

scramble = ["F", "R", "U2", "B'", "L'", "D'"]
print("\nApplying scramble:", " ".join(scramble))
for move in scramble:
    cube.apply_move(move)

print("\nAfter scramble:")
cube.display()

solution = ["D", "B", "L", "U'", "U'", "R'", "F'"]
print("\nApplying solution:", " ".join(solution))
for move in solution:
    cube.apply_move(move)

print("\nFinal state:")
cube.display()
print("Solved?", cube.solved())
