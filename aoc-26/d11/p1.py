input = open("input.txt").read().splitlines()


def parse(lines):
    instructions = []

    for line in lines:
        parts = line.strip().split(" if ")
        tokens = parts[0].split()

        op = tokens[3]
        x = int(tokens[4] if op == "+" else tokens[2])

        comparison = None
        y = None

        if len(parts) == 2:
            condition = parts[1].split()
            comparison = condition[1]
            y = int(condition[2])

        instructions.append((op, x, comparison, y))

    return instructions


def execute(instructions, acc):
    for op, x, comparison, y in instructions:
        if comparison == "<" and acc >= y:
            continue

        if comparison == ">" and acc <= y:
            continue

        if op == "+":
            acc += x
        else:
            acc = x - acc

    return acc


instructions = parse(input)
print(execute(instructions, 2026))
