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


def condition_met(acc, comparison, y):
    if comparison == "<":
        return acc < y

    if comparison == ">":
        return acc > y

    return True


def clip(interval, comparison, y, executed):
    lo, hi = interval

    if comparison is None:
        return interval if executed else None

    if comparison == "<":
        if executed:
            hi = min(hi, y - 1)
        else:
            lo = max(lo, y)

    if comparison == ">":
        if executed:
            lo = max(lo, y + 1)
        else:
            hi = min(hi, y)

    return (lo, hi) if lo <= hi else None


def count(intervals):
    return sum(hi - lo + 1 for lo, hi in intervals)


def predecessors(instruction, interval):
    op, x, comparison, y = instruction
    lo, hi = interval
    candidates = []

    # Hypothesis 1: instruction executed
    if op == "+":
        previous = (lo - x, hi - x)
    else:
        previous = (x - hi, x - lo)

    executed = clip(previous, comparison, y, True)
    skipped = clip(interval, comparison, y, False)

    if executed is not None:
        candidates.append(executed)

    if skipped is not None:
        candidates.append(skipped)
    return candidates


def merge(intervals):
    intervals.sort()
    merged = []

    for lo, hi in intervals:
        if len(merged) == 0:
            merged.append((lo, hi))
            continue

        prev_lo, prev_hi = merged[-1]

        if lo <= prev_hi + 1:
            merged[-1] = (prev_lo, max(prev_hi, hi))
        else:
            merged.append((lo, hi))

    return merged


def reverse_execute(instructions, target):
    frontier = [(target, target)]

    for instruction in reversed(instructions):
        candidates = []

        for interval in frontier:
            candidates.extend(predecessors(instruction, interval))

        frontier = merge(candidates)

        # Instrumentation
        print(len(frontier), count(frontier))

    return frontier


instructions = parse(input)
print(count(reverse_execute(instructions, 2026)))
