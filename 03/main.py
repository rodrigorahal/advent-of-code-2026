import fileinput


def parse():
    grid = []
    for line in fileinput.input():
        grid.append(line.strip())
    return grid


def corners(row, col, grid):
    H, W = len(grid), len(grid[0])
    C = []
    for d in range(1, H):
        for dr, dc in [(0, d), (d, d), (d, 0)]:
            if not (0 <= row + dr < H and 0 <= col + dc < H):
                break
        else:
            C.append([(row, col + d), (row + d, col + d), (row + d, col)])
    return C


def count(grid):
    C = 0
    for row, cols in enumerate(grid):
        for col, char in enumerate(cols):
            if char == ".":
                continue
            for candidates in corners(row, col, grid):
                if all(grid[cr][cc] == "#" for cr, cc in candidates):
                    C += 1
    return C


def count2(grid):
    C = 0
    T = trees(grid)
    for row1, col1 in T:
        for row2, col2 in T:
            candidates = corners2(row1, col1, row2, col2)
            if candidates and all((r, c) in T for (r, c) in candidates):
                C += 1
    return C


def corners2(row1, col1, row2, col2):
    dr = row2 - row1
    dc = col2 - col1

    row3, col3 = row2 + dc, col2 - dr
    row4, col4 = row3 - dr, col3 - dc

    if row1 <= row2 and col1 < col2:
        return [(row3, col3), (row4, col4)]
    return []


def display(grid):
    for row in grid:
        print(row)


def trees(grid):
    T = set()
    for row, cols in enumerate(grid):
        for col, char in enumerate(cols):
            if char == "#":
                T.add((row, col))
    return T


def main():
    grid = parse()
    display(grid)
    C = count(grid)
    print(f"Part 1: {C}")

    C = count2(grid)
    print(f"Part 2: {C}")


if __name__ == "__main__":
    main()
