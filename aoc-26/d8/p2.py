import math

input = [line.split(":")[1].strip() for line in open("input.txt").read().splitlines()]

seed, start, length = input[0], int(input[1]), int(input[2])

start += 100000000000000

password = ""


for pos in range(start, start + length):
    s = len(seed)

    while pos > s:
        delta = pos - s
        N = math.ceil((math.sqrt(1 + 8 * delta) - 1) / 2)
        end = s + N * (N + 1) // 2
        offset = end - pos
        pos = N + offset

    password += seed[int(pos - 1)]

print(password)
