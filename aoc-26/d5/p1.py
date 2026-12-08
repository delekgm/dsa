input = open("input.txt").read().strip().split(" ")

dispatch = {
    "append": lambda a: lambda x: int(f"{x}{a}") if x > 0 else a,
    "*": lambda a: lambda x: x * a,
    "/": lambda a: lambda x: int(x / a),
    "replace": lambda a, b: lambda x: int(str(x).replace(f"{a}", f"{b}") or 0),
    "oct": lambda: lambda x: int(f"{x:o}"),
    "bksp": lambda: lambda x: x // 10,
}


def parse_buttons(raw_buttons):
    buttons = []
    for button in raw_buttons:
        button = button.strip("[]")
        if button.isdigit():
            operand = int(button)
            buttons.append(dispatch["append"](operand))
        elif button.startswith("*"):
            operand = int(button[1:])
            buttons.append(dispatch["*"](operand))
        elif button.startswith("/"):
            operand = int(button[1:])
            buttons.append(dispatch["/"](operand))
        elif "->" in button:
            operands = [int(operand) for operand in button.split("->")]
            buttons.append(dispatch["replace"](*operands))
        elif button == "oct":
            buttons.append(dispatch["oct"]())
        elif button == "bksp":
            buttons.append(dispatch["bksp"]())
        else:
            print("No dispatch function for button:", button)
    return buttons


buttons = parse_buttons(input)

visited = {0}
frontier = {0}

while len(frontier) > 0:  # while is part to for i in 3 is part 1
    candidates = set()
    for num in frontier:
        for button in buttons:
            result = button(num)
            if result >= 10000:  # part 2
                continue
            candidates.add(result)
    next_frontier = candidates - visited
    visited = visited | next_frontier
    frontier = next_frontier
print(sum(visited))
