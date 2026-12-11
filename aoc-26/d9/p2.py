from collections import deque
import sys

UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
DIRECTIONS = [UP, DOWN, LEFT, RIGHT]
SHAPES = {
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {DOWN, LEFT},
    "L": {UP, RIGHT},
    "J": {UP, LEFT},
    "#": set(),
}
COSTS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def add(p, d):
    return (p[0] + d[0], p[1] + d[1])


def neg(d):
    return (-d[0], -d[1])


def solve(lines):
    board = {
        (r, c): set(COSTS) if ch == "." else {ch}
        for r, line in enumerate(lines)
        for c, ch in enumerate(line)
    }
    frontier = {p for p in board if len(board[p]) > 1}
    while frontier:
        p = frontier.pop()
        old = board[p]
        candidates = old
        for d in DIRECTIONS:
            candidates = {
                s
                for s in candidates
                if any(
                    (d in SHAPES[s]) == (neg(d) in SHAPES[t])
                    for t in board.get(add(p, d), {"#"})
                )
            }
        if not candidates:
            raise ValueError("Contradiction")
        if candidates != old:
            board[p] = candidates
            frontier.update(
                q for d in DIRECTIONS if (q := add(p, d)) in board and board[q] != {"#"}
            )
    traces = {p for p in board if board[p] != {"#"}}
    nodes = {p for p in traces if len(board[p]) > 1}
    fixed = traces - nodes
    total = sum(COSTS[next(iter(board[p]))] * (1 + p[0] + 1000 * p[1]) for p in fixed)
    # edges indexed by endpoint and direction, required if chain contains fixed vertices
    graph = {p: {} for p in nodes}
    covered = set()
    for p in nodes:
        for d in set.union(*(SHAPES[s] for s in board[p])):
            q = add(p, d)
            entry = neg(d)
            chain = []
            while q in fixed:
                shape = next(iter(board[q]))
                dirs = SHAPES[shape]
                if entry not in dirs:
                    raise ValueError("Incompatible chain")
                chain.append(q)
                out = next(iter(dirs - {entry}))
                q = add(q, out)
                entry = neg(out)
            if q not in nodes:
                raise ValueError("Invalid edge")
            graph[p][d] = (q, entry, bool(chain))
            covered.update(chain)
    if not nodes:
        if not fixed:
            return 0
        seen = set()
        p = next(iter(fixed))
        stack = [p]
        while stack:
            p = stack.pop()
            if p in seen:
                continue
            seen.add(p)
            stack.extend(
                add(p, d) for d in SHAPES[next(iter(board[p]))] if add(p, d) not in seen
            )
        if seen != fixed:
            raise ValueError("Disconnected fixed loops")
        return total
    if covered != fixed:
        raise ValueError("Disconnected fixed loop")
    # CSP search on contracted graph, propagate local port equality and exclude premature cycles
    domains = {
        p: {
            s
            for s in board[p]
            if all(
                not required or d in SHAPES[s]
                for d, (_, _, required) in graph[p].items()
            )
        }
        for p in nodes
    }

    def propagate(dom, queue):
        while queue:
            p = queue.pop()
            old = dom[p]
            new = old
            for d, (q, e, _) in graph[p].items():
                if q == p:
                    new = {s for s in new if (d in SHAPES[s]) == (e in SHAPES[s])}
                else:
                    new = {
                        s
                        for s in new
                        if any((d in SHAPES[s]) == (e in SHAPES[t]) for t in dom[q])
                    }
            if not new:
                return False
            if new != old:
                dom[p] = new
                queue.update(q for q, _, _ in graph[p].values())
        return True

    def connected_possible(dom):
        seen = set()
        stack = [next(iter(nodes))]
        while stack:
            p = stack.pop()
            if p in seen:
                continue
            seen.add(p)
            for d, (q, e, _) in graph[p].items():
                if q not in seen and any(d in SHAPES[s] for s in dom[p]):
                    stack.append(q)
        return len(seen) == len(nodes)

    sys.setrecursionlimit(max(1000, len(nodes) + 100))

    def search(dom, queue):
        if not propagate(dom, queue) or not connected_possible(dom):
            return None
        p = min(
            (p for p in nodes if len(dom[p]) > 1),
            key=lambda p: len(dom[p]),
            default=None,
        )
        if p is None:
            return dom
        for s in sorted(dom[p]):
            new = dom.copy()
            new[p] = {s}
            answer = search(new, {p} | {q for q, _, _ in graph[p].values()})
            if answer is not None:
                return answer
        return None

    answer = search(domains, set(nodes))
    if answer is None:
        raise ValueError("No solution")
    return total + sum(
        COSTS[next(iter(v))] * (1 + p[0] + 1000 * p[1]) for p, v in answer.items()
    )


if __name__ == "__main__":
    print(solve(open("input.txt").read().splitlines()))
