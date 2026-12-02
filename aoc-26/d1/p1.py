input = [line for line in open("input.txt").read().splitlines()]
full_parse = [int(num) for num in input]

counts = {}
for n in full_parse:
    if n in counts:
        counts[n] += 1
        continue
    counts[n] = 1
t3 = sorted(counts, key=counts.get, reverse=True)[:3]

result = 1
for t in t3:
    result *= t
print(result)