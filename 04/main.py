import fileinput


def parse():
    return [line.strip() for line in fileinput.input()]


def generate(barcode, size):
    seen = set()
    fixed = None
    for i, char in enumerate(barcode):
        if char != "?":
            seen.add(char)

    fixed = None
    sseen = set()
    for i, char in enumerate(barcode):
        if char == "?" or char in sseen:
            break
        sseen.add(char)
        fixed = i

    if fixed is not None:
        stack = [barcode[: fixed + 1]]
    else:
        stack = [char for char in seen]
    patterns = []
    while stack:
        curr = stack.pop()
        if len(curr) == size:
            patterns.append(curr)
            continue

        for char in seen:
            if len(curr) == size:
                patterns.append(curr)
            else:
                stack.append(curr + char)
    return patterns


def check(barcode, candidate):
    i = 0
    res = []
    while i < len(barcode):
        res.append(candidate[i % len(candidate)])
        i += 1

    for b, c in zip(barcode, res):
        if b == "?":
            continue
        if b != c:
            return False
    return True


def search(barcode):
    seen = set()
    for char in barcode:
        if char != "?":
            seen.add(char)
    if not seen or len(seen) == 1:
        return 1

    for size in range(len(seen), len(barcode) + 1):
        candidates = generate(barcode, size)
        for candidate in candidates:
            if check(barcode, candidate):
                return size
    raise ValueError(f"not found {barcode=}")


def count(barcodes):
    C = 0
    for barcode in barcodes:
        C += search(barcode)
    return C


def possible(barcode):
    seen = {char for char in barcode if char != "?"}
    for size in range(len(seen), len(barcode) + 1):
        for i in range(size):
            chars = set()
            j = i
            while j < len(barcode):
                if barcode[j] != "?":
                    chars.add(barcode[j])
                j += size
            if len(chars) > 1:
                break
        else:
            return size
    return -1


def main():
    barcodes = parse()
    print(f"Part 1: {count(barcodes)}")
    print(f"Part 2: {possible("".join(barcodes))}")


if __name__ == "__main__":
    main()
