input = [line.split(":")[1].strip() for line in open("input.txt").read().splitlines()]

seed, start, length = input[0], int(input[1]), int(input[2])

n = 0
while len(seed) <= start:
    section = seed[n : n * 2 + 1]
    seed += section[::-1]
    n += 1
print(seed[start - 1 : start + length - 1])
