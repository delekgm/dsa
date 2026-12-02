input = open("input.txt").read().strip()
total_dist = 0
curr_idx = 0

indices = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

for c in input:
    next_idx = indices[c]
    dist = (next_idx - curr_idx-1) % 6 + 1 # -1 then +1 moves the range from 0:len to 1:n
    total_dist += dist
    curr_idx = next_idx
print(total_dist)