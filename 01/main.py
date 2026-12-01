import fileinput
import math
from collections import Counter


def parse():
    return [int(line.strip()) for line in fileinput.input()]


def main():
    ids = parse()
    counts = sorted((c, id) for id, c in Counter(ids).items())
    part1 = math.prod(id for _, id in counts[-3:])
    print(f"Part 1: {part1}")
    part2 = math.prod(id for _, id in counts[:3])
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
