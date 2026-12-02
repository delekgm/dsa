input = open("input.txt").read().strip()
indices = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}
max_deficit = max((-indices[c]) % 6 for c in input)
print(6 * len(input) - max_deficit)