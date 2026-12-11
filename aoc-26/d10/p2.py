from heapq import heappush, heappop

input = open("input.txt").read()
blocks = input.strip().split("\n\n")
regions = []

# Parse
for block in blocks:
    path_tiles = set()
    robots = []
    shelters = set()

    for y, r in enumerate(block.splitlines()):
        for x, tile in enumerate(r):
            position = (x, y)

            if tile != "#":
                path_tiles.add(position)
            if tile == "@":
                robots.append(position)
            if tile == "S":
                shelters.add(position)
    regions.append((path_tiles, robots, shelters))


def compute_distances(path_tiles, shelters):
    frontier = shelters.copy()
    distances = {shelter: 0 for shelter in shelters}
    depth = 0
    while frontier:
        candidates = set()

        for pos in frontier:
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                px, py = pos
                neighbor = (px + dx, py + dy)

                if neighbor in path_tiles:
                    candidates.add(neighbor)
        frontier = candidates - distances.keys()
        depth += 1

        for pos in frontier:
            distances[pos] = depth
    return distances


def heuristic(state, distances):
    return max(distances[pos] for pos in state)


def astar(robots, path_tiles, shelters):
    distances = compute_distances(path_tiles, shelters)
    start = tuple(robots)

    queue = []
    heappush(queue, (heuristic(start, distances), 0, start))

    costs = {start: 0}

    while queue:
        f, g, state = heappop(queue)

        if g > costs[state]:
            continue

        if all(pos in shelters for pos in state):
            return g
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            next_state = []

            for px, py in state:
                neighbor = (px + dx, py + dy)

                if neighbor in path_tiles:
                    next_state.append(neighbor)
                else:
                    next_state.append((px, py))
            next_state = tuple(next_state)

            new_g = g + 1

            if new_g < costs.get(next_state, float("inf")):
                costs[next_state] = new_g

                h = heuristic(next_state, distances)
                f = new_g + h

                heappush(queue, (f, new_g, next_state))


result = 1
for path_tiles, robots, shelters in regions:
    result *= astar(robots, path_tiles, shelters)

print(result)
