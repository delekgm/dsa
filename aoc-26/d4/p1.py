input = "".join(open("input.txt").read().splitlines())

def minimum_instructions(code):
    n = len(code)

    for k in range(1, n+1):
        if is_valid(code, k):
            return k
    return 0

def is_valid(barcode, k):
    instructions = [None]*k
    
    for i, color in enumerate(barcode):
        if color == "?":
            continue
        pos = i % k
        if instructions[pos] is None:
            instructions[pos] = color
        elif instructions[pos] != color:
            return False
    return True
 
print(minimum_instructions(input))
