grid = [line for line in open("input.txt").read().splitlines()]

n = len(grid)
rows = {}
count = 0

for (i, row) in enumerate(grid):
    rows[i] = []
    for (j, _) in enumerate(row):
        if grid[i][j] == "#":
            rows[i].append(j)

for row, cols in rows.items():
    for i in range(0, len(cols)):
        left = cols[i]
        for j in range(i+1, len(cols)):
            right = cols[j]
            dist = right - left
            bottom = row + dist

            if bottom >= n:
                break

            if grid[bottom][left] == "#" and grid[bottom][right] == "#":
                count += 1
print(count)
