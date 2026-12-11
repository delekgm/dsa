input = open("input.txt").read()
blocks = input.strip().split("\n\n")
regions = []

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


def bfs(start, path_tiles, shelters):
    frontier = {start}
    visited = {start}
    depth = 0
    while frontier:
        if frontier & shelters:
            return depth
        candidates = set()

        for pos in frontier:
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                px, py = pos
                neighbor = (px + dx, py + dy)

                if neighbor in path_tiles:
                    candidates.add(neighbor)
        frontier = candidates - visited
        visited.update(frontier)
        depth += 1


result = 1
for path_tiles, robots, shelters in regions:
    instructions = 0

    for robot in robots:
        instructions += bfs(robot, path_tiles, shelters)
    result *= instructions

print(result)
