from collections import defaultdict
from sympy import SparseMatrix

input = open("input.txt").read().splitlines()

equations = []
names = set()

for line in input:
    if not line.strip():
        continue

    name, expression = line.split(" is ")
    coefficients = defaultdict(int)
    coefficients[name] = 1

    match expression.split():
        case ["at", position]:
            value = tuple(map(int, position.split(",")))

        case [offset, "from", ref]:
            coefficients[ref] -= 1
            value = tuple(map(int, offset.split(",")))

        case ["between", a, "and", b]:
            coefficients[name] += 1
            coefficients[a] -= 1
            coefficients[b] -= 1
            value = (0, 0)

    names.update(coefficients)
    equations.append((coefficients, value))

names = sorted(names)
indices = {name: i for i, name in enumerate(names)}
n = len(names)

entries = {}

for i, (coefficients, (x, y)) in enumerate(equations):
    for name, coefficient in coefficients.items():
        entries[i, indices[name]] = coefficient

    entries[i, n] = x
    entries[i, n + 1] = y

matrix = SparseMatrix(len(equations), n + 2, entries)
reduced, pivots = matrix.rref()

row = pivots.index(indices["X"])

print(reduced[row, n], reduced[row, n + 1])
