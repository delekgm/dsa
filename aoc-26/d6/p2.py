from collections import defaultdict
from itertools import product


def bfs(graph, start):
    frontier = {start}
    distances = {start: 0}
    depth = 0

    while len(frontier) > 0:
        candidates = set()
        for node in frontier:
            for conn in graph[node]:
                candidates.add(conn)
        next_frontier = candidates - set(distances.keys())
        depth += 1
        for node in next_frontier:
            distances[node] = depth
        frontier = next_frontier
    return distances


def relative_positions(node, a_dists, b_dists, w):
    dA = a_dists[node]
    dB = b_dists[node]

    x = (dA - dB + w) // 2
    y = dA - x

    return (x, y)


def transform(point, swap, sx, sy):
    x, y = point

    if swap:
        x, y = y, x

    return (x * sx, y * sy)


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


input = open("input.txt").read().splitlines()

graph = defaultdict(set)
# Parse input
for part in input:
    node = part.split("-")
    conns = set(int(n) for n in node[1].split(","))
    graph[int(node[0])] = graph[int(node[0])] | conns
    for conn in conns:
        graph[conn] = graph[conn] | {int(node[0])}

corners = {node for node, conns in graph.items() if len(conns) == 2}
a = corners.pop()
a_dists = bfs(graph, a)

b = min((k for k in a_dists if k != a and k in corners), key=a_dists.get)
w = a_dists[b]

b_dists = bfs(graph, b)

relative = {}

for node in [1, 2, 3, 2026]:
    relative[node] = relative_positions(node, a_dists=a_dists, b_dists=b_dists, w=w)

swap = [False, True]
sx = [-1, 1]
sy = [-1, 1]

absolute = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

for swap, sx, sy in product([False, True], [-1, 1], [-1, 1]):
    transformed = transform(relative[1], swap, sx, sy)
    translation = sub(absolute[1], transformed)

    p2 = add(transform(relative[2], swap, sx, sy), translation)
    p3 = add(transform(relative[3], swap, sx, sy), translation)

    if p2 == absolute[2] and p3 == absolute[3]:
        print(add(transform(relative[2026], swap, sx, sy), translation))
        break
