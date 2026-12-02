import fileinput
from collections import defaultdict, Counter


def parse():
    for line in fileinput.input():
        return line.strip()


def run(program, PATTERN):
    i = 0
    D = 0
    N = len(PATTERN)
    for color in program:
        d = 0
        while PATTERN[(i + 1) % N] != color:
            i += 1
            d += 1
        i += 1
        d += 1
        D += d
    return D


def order(PATTERN):
    ORDER = defaultdict(list)
    for i, char in enumerate(PATTERN):
        ORDER[char].append(char)
        for c in reversed(PATTERN[:i]):
            ORDER[char].append(c)
        for c in reversed(PATTERN[(i + 1) % len(PATTERN) :]):
            ORDER[char].append(c)
        ORDER[char] = "".join(ORDER[char])
    return ORDER


def rearrange(program, PATTERN):
    d, i = 0, 0
    char = PATTERN[i]
    ORDER = order(PATTERN)
    N = len(PATTERN)
    counter = Counter(program)
    while counter:
        if counter[char]:
            d += counter[char] * N
            del counter[char]
        for i, nxt in enumerate(ORDER[char]):
            if counter[nxt]:
                d += N - i
                counter[nxt] -= 1
                if not counter[nxt]:
                    del counter[nxt]
                char = nxt
                break
    return d


def main():
    PATTERN = "roygbv"
    program = parse()
    print(f"Part 1: {run(program, PATTERN)}")
    print(f"Part 2: {rearrange(program, PATTERN)}")


if __name__ == "__main__":
    main()
