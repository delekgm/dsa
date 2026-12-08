from collections import defaultdict

input = open("input.txt").read().splitlines()

graph = defaultdict(set)
# Parse input
for part in input:
    node = part.split("-")
    conns = set(node[1].split(","))
    graph[node[0]] = graph[node[0]] | conns
    for conn in conns:
        graph[conn] = graph[conn] | {node[0]}
# print(graph)

frontier = {node for node, conns in graph.items() if len(conns) in (2, 3)}
visited = frontier.copy()
# print(frontier)

while len(frontier) > 1:
    candidates = set()
    for node in frontier:
        for conn in graph[node]:
            candidates.add(conn)
        next_frontier = candidates - visited
    visited = visited | next_frontier
    frontier = next_frontier
print(frontier)
