from collections import Counter, deque

DIRECTIONS = {
    "N": (-1, 0),
    "E": (0, 1),
    "S": (1, 0),
    "W": (0, -1),
}

OPPOSITE = {
    "N": "S",
    "E": "W",
    "S": "N",
    "W": "E",
}


# Parse
def parse(text):
    recursive_templates = {}
    mundane = {}

    for block in text.strip().split('Room "')[1:]:
        name, body = block.split('":', 1)
        recursive_grid, mundane_grid = body.strip().split("\n\n")

        recursive_templates[name] = recursive_grid.splitlines()
        mundane[name] = mundane_grid.splitlines()
    return recursive_templates, mundane


# Helpers
def get_ports(grid):
    n = len(grid)
    mid = n // 2

    return {"N": (0, mid), "E": (mid, n - 1), "S": (n - 1, mid), "W": (mid, 0)}


# Inside the grid?
def inside(grid, row, col):
    return 0 <= row < len(grid) and 0 <= col < len(grid[0])


def traversal(room, entrance, exit):
    return (room, *sorted((entrance, exit)))


# Mundane room analysis
def bfs(grid, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        row, col = queue.popleft()
        for dr, dc in DIRECTIONS.values():
            nr, nc = row + dr, col + dc
            neighbor = (nr, nc)

            if not inside(grid, nr, nc):
                continue
            if grid[nr][nc] == "#":
                continue
            if neighbor in distances:
                continue

            distances[neighbor] = distances[(row, col)] + 1
            queue.append(neighbor)
    return distances


def primitive_costs(mundane):
    costs = {}

    for room, grid in mundane.items():
        ports = get_ports(grid)

        for entrance, position in ports.items():
            distances = bfs(grid, position)

            for exit, destination in ports.items():
                if entrance == exit:
                    continue

                if destination not in distances:
                    continue

                key = traversal(room, entrance, exit)
                costs[key] = distances[destination] + 1

    return costs


# Implicit recursive graph
def neighbors(template, state, costs):
    if state[0] == "boundary":
        return

    row, col, entrance = state
    room = template[row][col]

    for exit, (dr, dc) in DIRECTIONS.items():
        key = traversal(room, entrance, exit)

        if key not in costs:
            continue

        nr, nc = row + dr, col + dc

        if inside(template, nr, nc):
            yield (nr, nc, OPPOSITE[exit]), key
        elif get_ports(template)[exit] == (row, col):
            yield ("boundary", exit), key


# Composition pathfinding
def reconstruct_path(parents, start, goal):
    path = []
    state = goal

    while state != start:
        state, key = parents[state]
        path.append(key)
    return path[::-1]


def find_path(template, entrance, exit, costs):
    start = (*get_ports(template)[entrance], entrance)
    goal = ("boundary", exit)

    queue = deque([start])
    parents = {start: None}

    while queue:
        state = queue.popleft()

        if state == goal:
            return reconstruct_path(parents, start, goal)

        for neighbor, key in neighbors(template, state, costs):
            if neighbor in parents:
                continue

            parents[neighbor] = (state, key)
            queue.append(neighbor)

    return None


# Derive substitution rules
def derive_rules(templates, costs):
    rules = {}

    for room, entrance, exit in costs:
        path = find_path(
            templates[room],
            entrance,
            exit,
            costs,
        )

        assert path is not None, (room, entrance, exit)

        key = traversal(room, entrance, exit)
        rules[key] = Counter(path)

    return rules


# Eval the recurrence
def evaluate(costs, rules, depth):
    for _ in range(depth):
        costs = {
            key: sum(costs[child] * count for child, count in rule.items())
            for key, rule in rules.items()
        }
    return costs


# Run
templates, mundane = parse(open("input.txt").read())
costs = primitive_costs(mundane)
rules = derive_rules(templates, costs)
costs = evaluate(costs, rules, depth=9)

print(costs[traversal("T", "W", "E")] - 1)

