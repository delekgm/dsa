input = open("input.txt").read().splitlines()

UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)

SHAPES = {
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {DOWN, LEFT},
    "L": {UP, RIGHT},
    "J": {UP, LEFT},
    "#": set(),
}

board = {}
frontier = set()

# Parse grid
for r in range(len(input)):
    for c in range(len(input[0])):
        pos = (r, c)
        if input[r][c] == ".":  # tile is damaged
            board[pos] = set(SHAPES.keys()) - {"#"}
            frontier.add(pos)
        else:
            board[pos] = {input[r][c]}


def reduce_candidates(board, pos):
    candidates = board[pos]

    for dir in [UP, DOWN, LEFT, RIGHT]:
        dr, dc = dir
        r, c = pos

        neighbor_pos = (r + dr, c + dc)
        opposite = (-dr, -dc)

        neighbor_candidates = board.get(neighbor_pos, {"#"})

        candidates = {
            candidate
            for candidate in candidates
            if any(
                (dir in SHAPES[candidate]) == (opposite in SHAPES[n])
                for n in neighbor_candidates
            )
        }

    return candidates


while len(frontier) > 0:
    next_frontier = set()

    for pos in frontier:
        previous = board[pos]
        reduced = reduce_candidates(board, pos)

        if reduced != previous:
            board[pos] = reduced

            for dir in [UP, DOWN, LEFT, RIGHT]:
                dr, dc = dir
                r, c = pos
                n_pos = (r + dr, c + dc)
                if n_pos in board and len(board[n_pos]) > 1:
                    next_frontier.add(n_pos)
    frontier = next_frontier

COSTS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

total = 0

for pos, candidates in board.items():
    r, c = pos
    if len(candidates) == 1:
        shape = candidates.pop()

        if shape != "#":
            total += COSTS[shape] * (1 + r + 1000 * c)

print(total)
