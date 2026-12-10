input = open("input.txt").read().splitlines()


def parse(input):
    instructions = {}
    coordinates = {}

    for line in input:
        name, expression = line.split("is")
        name = name.strip()
        tokens = expression.strip().split(" ")

        match tokens:
            case ["at", position]:
                coordinates[name] = parse_pair(position)
            case [offset, "from", ref_node]:
                instructions[name] = ("from", parse_pair(offset), ref_node)
            case ["between", a, "and", b]:
                instructions[name] = ("between", a, b)
    return (instructions, coordinates)


def parse_pair(value):
    x, y = value.split(",")
    return (int(x), int(y))


def resolve(node):
    if node in cooridinates:
        return cooridinates[node]
    match instructions[node]:
        case ("from", offset, ref_node):
            x, y = resolve(ref_node)
            dx, dy = offset
            result = (x + dx, y + dy)
        case ("between", a, b):
            ax, ay = resolve(a)
            bx, by = resolve(b)
            result = ((ax + bx) // 2), ((ay + by) // 2)
    cooridinates[node] = result
    return result


instructions, cooridinates = parse(input)
print(resolve("SHOVEL"))
