from dataclasses import dataclass
from functools import cache


# ---------- Data structures & parsing ----------

@dataclass
class Region:
    width: int
    height: int
    counts: list[int]  # counts[i] = number of pieces of shape i to place


def normalize(coords):
    """Shift coords so that min x = 0 and min y = 0, and sort them."""
    min_x = min(x for x, y in coords)
    min_y = min(y for x, y in coords)
    return sorted((x - min_x, y - min_y) for x, y in coords)


def parse_shapes(shape_lines):
    """
    shape_lines: list of strings for the shape section.
    Returns: list of base shapes, each a list[(x,y)] normalized.
    """
    shapes = []
    i = 0
    while i < len(shape_lines):
        line = shape_lines[i].strip()
        if not line:
            i += 1
            continue

        if line.endswith(':'):
            # we ignore the index label; order in the list is the shape index
            i += 1
            block = []
            # collect non-empty, non-"X:" lines until blank or next header
            while i < len(shape_lines):
                l = shape_lines[i].rstrip('\n')
                if not l.strip():
                    break
                if l.strip().endswith(':'):
                    break
                block.append(l)
                i += 1

            coords = []
            for y, row in enumerate(block):
                for x, ch in enumerate(row):
                    if ch == '#':
                        coords.append((x, y))

            shapes.append(normalize(coords))
        else:
            i += 1

    return shapes


def parse_regions(region_lines):
    regions = []
    for line in region_lines:
        line = line.strip()
        if not line:
            continue
        dim_part, counts_part = line.split(':')
        w_str, h_str = dim_part.split('x')
        width = int(w_str)
        height = int(h_str)
        counts = [int(x) for x in counts_part.strip().split()]
        regions.append(Region(width, height, counts))
    return regions


def parse_input(text: str):
    """
    Your sample input (and AoC-style) has each shape block separated by blank lines,
    then a final block with only region lines.

    We treat:
      - all sections except the last as shapes
      - last section as regions
    """
    sections = text.strip().split('\n\n')

    shape_text = '\n\n'.join(sections[:-1])
    region_text = sections[-1]

    shape_lines = shape_text.splitlines()
    region_lines = region_text.splitlines()

    shapes = parse_shapes(shape_lines)
    regions = parse_regions(region_lines)
    return shapes, regions


# ---------- Shape orientation generation ----------

def rotate_90(coords):
    # rotate 90° clockwise: (x, y) -> (y, -x)
    return [(y, -x) for (x, y) in coords]


def flip_x(coords):
    # mirror horizontally: (x, y) -> (-x, y)
    return [(-x, y) for (x, y) in coords]


def all_orientations(base_shape):
    """
    Return all distinct orientations of base_shape (rotations + flip),
    each normalized so min x = min y = 0.
    """
    seen = set()
    result = []

    variants = [base_shape]
    for _ in range(3):
        variants.append(rotate_90(variants[-1]))

    for v in variants:
        for w in (v, flip_x(v)):
            norm = tuple(normalize(w))
            if norm not in seen:
                seen.add(norm)
                result.append(list(norm))
    return result


# ---------- Region-specific precomputation ----------

def build_pieces(region: Region, shape_area: list[int]) -> tuple[int, ...]:
    """
    Flatten counts into a list of shape indices, then sort by area descending.
    """
    pieces = []
    for idx, count in enumerate(region.counts):
        pieces.extend([idx] * count)
    pieces.sort(key=lambda i: -shape_area[i])
    return tuple(pieces)


def precompute_placements_for_region(region: Region, orientations: list[list[list[tuple[int, int]]]]):
    """
    For a given region (width x height), and the global orientations list:

    Return placements_per_shape: list where placements_per_shape[sidx] is a list
    of bitmasks, each representing one valid placement of shape sidx in this region.
    """
    W, H = region.width, region.height
    placements_per_shape: list[list[int]] = [[] for _ in range(len(orientations))]

    for sidx, olist in enumerate(orientations):
        for ori in olist:
            max_x = max(x for x, y in ori)
            max_y = max(y for x, y in ori)

            # py ranges so that py + max_y < H => py <= H - max_y - 1
            # so py in range(H - max_y)
            # BUT since max_y is inclusive index, the height = max_y+1
            # => py in [0 .. H - (max_y+1)]
            for py in range(H - max_y):
                for px in range(W - max_x):
                    mask = 0
                    for (sx, sy) in ori:
                        x = px + sx
                        y = py + sy
                        bit = y * W + x
                        mask |= (1 << bit)
                    placements_per_shape[sidx].append(mask)

    return placements_per_shape


# ---------- Core solver for one region (bitmask + memoized DFS) ----------

def can_fit_region(region: Region, orientations, shape_area) -> bool:
    W, H = region.width, region.height
    pieces = build_pieces(region, shape_area)

    # Quick area fail: too much total tile area for this board
    total_area = sum(shape_area[i] for i in pieces)
    if total_area > W * H:
        return False

    placements = precompute_placements_for_region(region, orientations)

    # Precompute suffix remaining area for pruning
    suffix_remaining = [0] * (len(pieces) + 1)
    for i in range(len(pieces) - 1, -1, -1):
        suffix_remaining[i] = suffix_remaining[i + 1] + shape_area[pieces[i]]

    @cache
    def dfs(k: int, board_mask: int) -> bool:
        # All pieces placed
        if k == len(pieces):
            return True

        occupied = board_mask.bit_count()
        remaining_area = suffix_remaining[k]
        # If occupied cells + remaining minimum area exceeds total cells, prune
        if occupied + remaining_area > W * H:
            return False

        shape_idx = pieces[k]

        # Try every precomputed placement for this shape
        for pmask in placements[shape_idx]:
            # overlap check: if any bit is already occupied, skip
            if pmask & board_mask:
                continue

            if dfs(k + 1, board_mask | pmask):
                return True

        return False

    return dfs(0, 0)


# ---------- Solve full input ----------

def solve(text: str) -> int:
    shapes, regions = parse_input(text)
    shape_area = [len(s) for s in shapes]
    orientations = [all_orientations(s) for s in shapes]

    count_ok = 0
    for region in regions:
        if can_fit_region(region, orientations, shape_area):
            count_ok += 1
    return count_ok


if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.read()
    print(solve(data))
