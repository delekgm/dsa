grid = [line for line in open("input.txt").read().splitlines()]

n = len(grid)
trees = []
count = 0

for y in range(n):
    for x in range(n):
        if grid[y][x] == "#":
            trees.append((x, y))

for i in range(len(trees)):
    ax, ay = trees[i]

    for j in range(i+1, len(trees)):
        bx, by = trees[j]

        dx = bx - ax
        dy = by - ay

        if dy > ax:
            break
        if dy > n - 1 - ay:
            break

        if dx <= 0:
            continue
        # Check bottom boundary
        if dx + dy > n - 1 - ay:
            continue

        # rotate the vector
        rx = -dy
        ry = dx

        # calculate remaining corners
        cx = bx + rx
        cy = by + ry

        dx = ax + rx
        dy = ay + ry

        if grid[cy][cx] == "#" and grid[dy][dx] == "#":
            count += 1

print(count)

# A --- B
# |     | <- It's a square
# |     |
# D --- C

# Canonical ordering: Preventing duplicates by construction rather than deduplication.

# Sparse representations: Generating candidates from existing objects rather than empty space.

# Vector geometry: Constructing rotated shapes using integer arithmetic.

# Geometric pruning: Using spatial constraints to eliminate impossible candidates.

# Monotonicity: Recognizing when data ordering makes early termination safe.

# Data structure trade-offs: Choosing between lists, sets, and direct grid access.