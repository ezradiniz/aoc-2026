import sys


def min_count(barcode):
    n = len(barcode)
    for size in range(1, n + 1):
        can = True
        bucket = {}
        for i, c in enumerate(barcode):
            if c == "?":
                continue
            slot = i % size
            if slot in bucket and bucket[slot] != c:
                can = False
                break
            bucket[slot] = c
        if can:
            return size
    return n


def solve1(lst):
    return sum(min_count(barcode) for barcode in lst)


def solve2(barcode):
    return min_count(barcode)


def main():
    data = sys.stdin.read().strip()
    lst = data.split("\n")

    out1 = solve1(lst)
    out2 = solve2("".join(lst))

    print("Part 1:", out1)
    print("Part 2:", out2)


if __name__ == "__main__":
    main()
