"""
Efficient corner pattern database for Rubik's Cube
"""
from collections import deque
import pickle
from tqdm import tqdm
from cube import Cube


ACTIONS = [
    ('h', 0, 0), ('h', 0, 1), ('h', 1, 0), ('h', 1, 1), ('h', 2, 0), ('h', 2, 1),
    ('v', 0, 0), ('v', 0, 1), ('v', 1, 0), ('v', 1, 1), ('v', 2, 0), ('v', 2, 1),
    ('s', 0, 0), ('s', 0, 1), ('s', 1, 0), ('s', 1, 1),
]

def extract_corners(cube_tuple):
    corners = []
    idx = 0
    for face_idx in range(6):
        for row_idx in range(3):
            for col_idx in range(3):
                if (row_idx, col_idx) in [(0,0),(0,2),(2,0),(2,2)]:
                    corners.append(cube_tuple[idx])
                idx += 1
    return tuple(corners)


def corner_state_key(cube_tuple):
    """Use tuple for key (fast and hashable)"""
    corners = extract_corners(cube_tuple)
    return ''.join(corners)


def is_move_opposite(move1, move2):
    if move1 is None:
        return False
    return (move1[0] == move2[0] and move1[1] == move2[1] and move1[2] != move2[2])


def build_corner_db(max_moves=6):
    solved = Cube()
    solved_tuple = solved.to_tuple()
    start_key = corner_state_key(solved_tuple)

    heuristic = {start_key: 0}
    queue = deque([(solved_tuple, 0, None)])

    visited = set([start_key])

    with tqdm(desc="Building DB", unit=" states") as pbar:
        pbar.update(1)

        while queue:
            state_tuple, depth, last_move = queue.popleft()

            if depth >= max_moves:
                continue

            for action in ACTIONS:
                if is_move_opposite(last_move, action):
                    continue

                cube = Cube.from_tuple(state_tuple)

                if action[0] == 'h':
                    cube.horizontal_twist(action[1], action[2])
                elif action[0] == 'v':
                    cube.vertical_twist(action[1], action[2])
                elif action[0] == 's':
                    cube.side_twist(action[1], action[2])

                new_state = cube.to_tuple()
                new_key = corner_state_key(new_state)
                new_depth = depth + 1

                if new_key not in heuristic:
                    heuristic[new_key] = new_depth
                    queue.append((new_state, new_depth, action))
                    visited.add(new_key)
                    pbar.update(1)

    print(f"\nCorner DB built with {len(heuristic)} unique states (depth {max_moves})")
    return heuristic


if __name__ == '__main__':
    print("Building corner-only pattern database...")
    heuristic = build_corner_db(max_moves=6)

    print("Saving to heuristic.pkl...")
    with open('heuristic.pkl', 'wb') as f:
        pickle.dump(heuristic, f)

    print(f"Done! Saved {len(heuristic)} corner states")